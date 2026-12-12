const zeromq = require('zeromq');

const socket = new zeromq.Pull();

runWorker();

async function runWorker() {
    socket.connect('tcp://127.0.0.1:9000');
    console.log("Producer'a baglandi...");

    for await (const [message] of socket) {
        console.log(`Gelen mesaj: ${message.toString()}`);
    }
}