// 掷骰子：模拟掷 N 个 M 面骰子，输出每次点数和总和。
//
// 运行: node dice.js [个数，默认 2] [面数，默认 6]
const n = parseInt(process.argv[2] || "2", 10);
const sides = parseInt(process.argv[3] || "6", 10);
const rolls = [];
for (let i = 0; i < n; i++) {
  rolls.push(1 + Math.floor(Math.random() * sides));
}
const sum = rolls.reduce((a, b) => a + b, 0);
console.log(`掷出: ${rolls.join(", ")}，总和: ${sum}`);
