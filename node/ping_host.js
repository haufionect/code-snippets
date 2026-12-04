// 检查主机连通：对给定的主机做 TCP 连接测试（默认 80 端口）。
//
// 运行: node ping_host.js <主机> [端口，默认 80] [超时毫秒，默认 3000]
const net = require("net");

const host = process.argv[2];
if (!host) {
  console.log("用法: node ping_host.js <主机> [端口] [超时毫秒]");
  process.exit(1);
}
const port = parseInt(process.argv[3] || "80", 10);
const timeout = parseInt(process.argv[4] || "3000", 10);
const sock = net.connect(port, host);
const timer = setTimeout(() => {
  console.log(`${host}:${port} 不通：超时`);
  sock.destroy();
}, timeout);
sock.on("connect", () => {
  clearTimeout(timer);
  console.log(`${host}:${port} 连通`);
  sock.end();
});
sock.on("error", (e) => {
  clearTimeout(timer);
  console.log(`${host}:${port} 不通：${e.message}`);
});
