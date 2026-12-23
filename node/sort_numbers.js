// 把命令行给的数字从小到大排序
// 用法: node sort_numbers.js 5 2 8 1
const nums = process.argv.slice(2).map(Number);
const list = nums.length ? nums : [5, 2, 8, 1];
list.sort((a, b) => a - b);
console.log(list);
