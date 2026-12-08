// FizzBuzz：3 的倍数打印 Fizz，5 的倍数打印 Buzz，都是打印 FizzBuzz
// 用法: node fizzbuzz.js [n]
const n = Number(process.argv[2] || 20);
for (let i = 1; i <= n; i++) {
  if (i % 15 === 0) console.log("FizzBuzz");
  else if (i % 3 === 0) console.log("Fizz");
  else if (i % 5 === 0) console.log("Buzz");
  else console.log(i);
}
