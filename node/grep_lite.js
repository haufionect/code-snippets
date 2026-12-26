// 简易 grep：在文件里查找包含关键字的行，输出行号和内容。
//
// 运行: node grep_lite.js <关键字> <文件路径> [-i 忽略大小写]
const fs = require("fs");

const args = process.argv.slice(2).filter((a) => a !== "-i");
const ignoreCase = process.argv.includes("-i");
if (args.length !== 2) {
  console.log("用法: node grep_lite.js <关键字> <文件路径> [-i]");
  process.exit(1);
}
const [keyword, file] = args;
const lines = fs.readFileSync(file, "utf8").split("\n");
lines.forEach((line, i) => {
  const hay = ignoreCase ? line.toLowerCase() : line;
  const key = ignoreCase ? keyword.toLowerCase() : keyword;
  if (hay.includes(key)) {
    console.log(`${i + 1}: ${line}`);
  }
});
