"""Fail-closed release-asset YouTube uploader. Credentials exist only in Actions Secrets."""
import os,json,hashlib,pathlib,datetime,urllib.request,urllib.parse,subprocess,sys

def main():
    from google.oauth2.credentials import Credentials
    from google.auth.transport.requests import Request
    from googleapiclient.discovery import build
    from googleapiclient.http import MediaFileUpload
    m=json.loads(os.environ['YOUTUBE_UPLOAD_METADATA'])
    assert m.get('audio_reviewed') is True and m.get('editorial_reviewed') is True, 'Complete playback and editorial QC required'
    assert m.get('title') and m.get('description') and len(m['title'])<=100
    mode=m.get('mode','unlisted')
    assert mode in ('unlisted','schedule')
    if mode=='schedule':
        assert os.environ.get('YOUTUBE_UNLISTED_TEST_PASSED')=='true', 'Verify an UNLISTED API upload before scheduling'
        when=datetime.datetime.fromisoformat(m['publishAt'].replace('Z','+00:00'))
        assert when.tzinfo and when>datetime.datetime.now(datetime.timezone.utc)
    if m.get('roundup'):
        playlist=os.environ.get('YOUTUBE_ROUNDUPS_PLAYLIST_ID','')
        assert playlist.startswith('PL') and len(playlist)>20, 'Full verified playlist ID required before upload'
    tag=os.environ.get('YOUTUBE_RELEASE_TAG') or 'media-review-'+os.environ['GITHUB_RUN_ID']
    assert tag and '/' not in tag and '..' not in tag
    repo=os.environ['GITHUB_REPOSITORY']
    root='https://api.github.com/repos/'+repo+'/releases/tags/'+urllib.parse.quote(tag,safe='')
    req=urllib.request.Request(root,headers={'Accept':'application/vnd.github+json','Authorization':'Bearer '+os.environ['GH_TOKEN']})
    with urllib.request.urlopen(req) as r: release=json.load(r)
    assert not any(a['name']=='youtube-upload-receipt.json' for a in release['assets']), 'Upload receipt already exists; never duplicate upload'
    assets=[a for a in release['assets'] if a['name']=='signal-desk-HQ.mp4']
    assert len(assets)==1, 'Expected original full-quality release MP4'
    file=pathlib.Path('youtube-source.mp4')
    digest=hashlib.sha256()
    with urllib.request.urlopen(assets[0]['browser_download_url']) as r,file.open('wb') as f:
        while True:
            b=r.read(1024*1024)
            if not b: break
            digest.update(b);f.write(b)
    assert digest.hexdigest()==m['reviewed_sha256'], 'QC must match exact original release bytes'
    assert file.stat().st_size==assets[0]['size'], 'Incomplete download'
    raw=json.loads(os.environ['YOUTUBE_OAUTH_JSON'])
    assert all(raw.get(k) for k in ('client_id','client_secret','refresh_token'))
    creds=Credentials(token=None,refresh_token=raw['refresh_token'],token_uri='https://oauth2.googleapis.com/token',client_id=raw['client_id'],client_secret=raw['client_secret'])
    creds.refresh(Request())
    youtube=build('youtube','v3',credentials=creds,cache_discovery=False)
    channel=youtube.channels().list(part='id,snippet',mine=True).execute()['items']
    assert len(channel)==1 and channel[0]['id']==os.environ['YOUTUBE_CHANNEL_ID'], 'Wrong authorized channel; upload blocked'
    status={'privacyStatus':'unlisted' if mode=='unlisted' else 'private','selfDeclaredMadeForKids':False,'containsSyntheticMedia':True}
    if mode=='schedule': status['publishAt']=m['publishAt']
    body={'snippet':{'title':m['title'],'description':m['description'],'categoryId':'25','defaultLanguage':'en'},'status':status}
    request=youtube.videos().insert(part='snippet,status',body=body,notifySubscribers=False,media_body=MediaFileUpload(str(file),mimetype='video/mp4',chunksize=8*1024*1024,resumable=True))
    response=None
    while response is None:
        _,response=request.next_chunk(num_retries=5)
    vid=response['id']
    receipt={'videoId':vid,'url':'https://www.youtube.com/watch?v='+vid,'release':tag,'sha256':digest.hexdigest(),'requestedMode':mode,'returnedStatus':response.get('status',{}),'uploadedAt':datetime.datetime.now(datetime.timezone.utc).isoformat()}
    # Persist immediately. A failed/unknown upload is NEVER automatically dispatched again.
    pathlib.Path('youtube-upload-receipt.json').write_text(json.dumps(receipt,indent=2))
    subprocess.run(['gh','release','upload',tag,'youtube-upload-receipt.json'],check=True)
    if m.get('roundup'):
        playlist=os.environ.get('YOUTUBE_ROUNDUPS_PLAYLIST_ID','')
        assert playlist.startswith('PL') and len(playlist)>20, 'Full verified playlist ID required'
        youtube.playlistItems().insert(part='snippet',body={'snippet':{'playlistId':playlist,'resourceId':{'kind':'youtube#video','videoId':vid}}}).execute()
    checked=youtube.videos().list(part='status',id=vid).execute()['items'][0]['status']
    receipt['verifiedStatus']=checked
    pathlib.Path('youtube-upload-receipt.json').write_text(json.dumps(receipt,indent=2))
    subprocess.run(['gh','release','upload',tag,'youtube-upload-receipt.json','--clobber'],check=True)
    print(receipt['url'])
    if mode=='unlisted': assert checked['privacyStatus']=='unlisted', 'YouTube did not grant UNLISTED visibility; inspect project audit restrictions'
    else: assert checked['privacyStatus']=='private' and checked.get('publishAt'), 'YouTube did not accept schedule'
    with open(os.environ['GITHUB_STEP_SUMMARY'],'a') as f: f.write('YouTube upload: '+receipt['url']+'\nRequested: '+mode+'; actual: '+checked['privacyStatus']+'\n')

if __name__=='__main__':
    try: main()
    except Exception as e:
        # Do not print credential-bearing request objects, headers, URLs, or OAuth responses.
        print('Upload stopped safely:',type(e).__name__,file=sys.stderr)
        print('Inspect any release receipt and YouTube Studio before retrying. No automatic redispatch.',file=sys.stderr)
        sys.exit(1)
