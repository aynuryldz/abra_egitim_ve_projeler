const zeromq = require('zeromq');

// Soket türü
const socket = new zeromq.Push();

runProducer();

async function runProducer() {
    await socket.bind('tcp://127.0.0.1:9000');
    console.log('Producer veri gönderme işlemi için hazir...');

    process.stdin.on('data', async (data) => {
        for (let i = 0; i < 1000; i++) {
            await socket.send('Bu bilgi producer tarafindan gönderildi job(#' + i + ')');
        await new Promise(resolve => setTimeout(resolve, 2000)); // 2 saniye bekle
        }

    });
}