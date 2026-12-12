// 打印前 n 个斐波那契数
// 用法: node fibonacci.js [n]
function fibs(n) {
  const out = [];
  let a = 0;
  let b = 1;
  for (let i = 0; i < n; i++) {
    out.push(a);
    [a, b] = [b, a + b];
  }
  return out;
}

const n = Number(process.argv[2] || 10);
console.log(fibs(n).join(" "));
