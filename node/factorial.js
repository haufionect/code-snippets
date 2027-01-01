#!/usr/bin/env node
// 求 n 的阶乘。
//
// 用法:
//     node factorial.js <非负整数>

function factorial(n) {
  let result = 1;
  for (let i = 2; i <= n; i++) {
    result *= i;
  }
  return result;
}

const arg = process.argv[2];
if (arg === undefined) {
  console.log(`用法: ${process.argv[1]} <非负整数>`);
  process.exit(1);
}
const n = Number(arg);
if (!Number.isInteger(n) || n < 0) {
  console.log("请输入一个非负整数");
  process.exit(1);
}
console.log(factorial(n));
