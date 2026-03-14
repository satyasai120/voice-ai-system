let socket;
let mediaRecorder;

async function startRecording() {

    socket = new WebSocket("ws://localhost:8000/ws");

    const stream = await navigator.mediaDevices.getUserMedia({ audio: true });

    mediaRecorder = new MediaRecorder(stream);

    mediaRecorder.ondataavailable = async (event) => {

        if (socket.readyState === WebSocket.OPEN) {

            const buffer = await event.data.arrayBuffer();

            socket.send(buffer);

        }

    };

    mediaRecorder.start(100); 
}