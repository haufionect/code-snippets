#!/usr/bin/env node
// 判断两个单词是不是变位词（字母相同、顺序不同）。
//
// 用法:
//     node anagram.js <单词1> <单词2>

function isAnagram(a, b) {
  const norm = (s) => [...s.toLowerCase()].sort().join("");
  return norm(a) === norm(b);
}

const [a, b] = process.argv.slice(2);
if (process.argv.length !== 4) {
  console.log(`用法: ${process.argv[1]} <单词1> <单词2>`);
  process.exit(1);
}
console.log(isAnagram(a, b) ? "是变位词" : "不是变位词");
