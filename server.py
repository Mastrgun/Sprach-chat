# Datei: server.py
import socketio
import eventlet

# Erstelle einen Socket.IO Server
sio = socketio.Server(async_mode='eventlet')
# Erstelle die Web-App
app = socketio.WSGIApp(sio)

print("Server startet...")

@sio.event
def connect(sid, environ):
    print(f"User verbunden: {sid}")

@sio.event
def disconnect(sid):
    print(f"User getrennt: {sid}")

@sio.event
def audio_stream(sid, data):
    # Der Server empfängt Audio von einem Client
    # und sendet es sofort an ALLE ANDEREN (broadcast) weiter.
    # skip_sid=sid sorgt dafür, dass du dich nicht selbst hörst.
    sio.emit('audio_replay', data, skip_sid=sid)

if __name__ == '__main__':
    # Startet den Server auf Port 5000
    eventlet.wsgi.server(eventlet.listen(('', 5000)), app)