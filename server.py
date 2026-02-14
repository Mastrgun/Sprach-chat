import socketio
import eventlet

sio = socketio.Server(async_mode='eventlet')
app = socketio.WSGIApp(sio)

print("Server (v2 Rooms) startet...")

@sio.event
def connect(sid, environ):
    print(f"User verbunden: {sid}")

@sio.event
def disconnect(sid):
    # Verlässt automatisch alle Räume
    print(f"User getrennt: {sid}")

@sio.on('join_room')
def on_join(sid, room_name):
    # User tritt einem Raum bei
    sio.enter_room(sid, room_name)
    print(f"{sid} ist Raum '{room_name}' beigetreten.")

@sio.on('audio_stream')
def audio_stream(sid, data):
    # data ist jetzt ein Dictionary: {'audio': bytes, 'room': 'Gaming'}
    room = data.get('room')
    audio_bytes = data.get('audio')
    
    if room and audio_bytes:
        # Nur an Leute im GLEICHEN Raum senden
        sio.emit('audio_replay', audio_bytes, room=room, skip_sid=sid)

if __name__ == '__main__':
    eventlet.wsgi.server(eventlet.listen(('', 5000)), app)
