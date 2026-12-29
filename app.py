from flask import Flask, request
import subprocess, os
app = Flask(__name__)
proc = None

@app.after_request
def cors(r):
    r.headers['Access-Control-Allow-Origin']='*'
    r.headers['Access-Control-Allow-Headers']='*'
    return r

@app.route('/')
def home():
    return 'Server chal raha hai'

@app.route('/live', methods=['POST'])
def live():
    global proc
    f = request.files['video']
    f.save('video.mp4')
    key = request.form['key']
    url = f'rtmp://a.rtmp.youtube.com/live2/{key}'
    if proc: proc.kill()
    proc = subprocess.Popen(['ffmpeg','-re','-stream_loop','-1','-i','video.mp4','-c:v','libx264','-preset','veryfast','-b:v','2500k','-c:a','aac','-b:a','128k','-f','flv',url])
    return 'Live shuru ho gaya'

@app.route('/stop')
def stop():
    global proc
    if proc: proc.kill()
    return 'Live band ho gaya'

app.run(host='0.0.0.0', port=int(os.environ.get('PORT',5000)))
