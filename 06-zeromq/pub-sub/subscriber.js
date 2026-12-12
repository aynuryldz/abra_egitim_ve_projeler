const zeromq = require("zeromq");

// Soket türü
const socket = new zeromq.Subscriber();
const channelName = process.argv[2] || "kablosuzkedi"; // Komut satırından kanal adı alınabilir, yoksa varsayılan olarak "kablosuzkedi" kullanılır

runSubscriber();

async function runSubscriber() {
    await socket.connect("tcp://127.0.0.1:9000");
    console.log("## Subscriber baglandi...");
    await socket.subscribe(channelName);
    console.log(`## Subscriber ${channelName} kanalina abone oldu`);

    for await (const [topic, message] of socket) {
        console.log(`TOPIC => ${topic}, MESSAGE => ${message}`);
    }
}