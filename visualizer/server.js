const express = require("express");
const http = require("http");
const { Server } = require("socket.io");
const redis = require("redis");

const app = express();
const server = http.createServer(app);
const io = new Server(server);

const client = redis.createClient({ url: "redis://redis:6379" });
client.on("error", (err) => console.log("Redis Client Error", err));

const wordCounts = {};

async function start() {
  await client.connect();
  console.log("Conectado a Redis. Esperando palabras...");

  app.use(express.static("public"));

  while (true) {
    try {
      const result = await client.brPop("words_queue", 0);
      const payload = JSON.parse(result.element);

      const { repo, language, words } = payload;

      io.emit("repo_status", { repo, language });

      words.forEach((w) => {
        const key = `${language}:${w}`;
        wordCounts[key] = (wordCounts[key] || 0) + 1;
      });

      const topN = Object.entries(wordCounts)
        .sort((a, b) => b[1] - a[1])
        .slice(0, 15)
        .map(([key, count]) => {
          const [language, word] = key.split(":");
          return { word, language, count };
        });

      io.emit("update", topN);
    } catch (e) {
      console.error("Error procesando cola:", e);
    }
  }
}

server.listen(3000, () => {
  console.log("Visualizer en puerto 3000");
  start();
});
