// 输出文件末尾 N 行（简易 tail）。
//
// 运行: node tail_lines.js <文件路径> [行数，默认 10]
const fs = require("fs");

const file = process.argv[2];
if (!file) {
  console.log("用法: node tail_lines.js <文件路径> [行数]");
  process.exit(1);
}
const n = parseInt(process.argv[3] || "10", 10);
const lines = fs.readFileSync(file, "utf8").split("\n");
if (lines.length && lines[lines.length - 1] === "") lines.pop();
for (const line of lines.slice(-n)) {
  console.log(line);
}
