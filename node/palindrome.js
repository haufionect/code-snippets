// 判断字符串是不是回文（正反读都一样）
// 用法: node palindrome.js [字符串]
function isPalindrome(s) {
  const t = s.toLowerCase().replace(/[^a-z0-9]/g, "");
  return t === t.split("").reverse().join("");
}

const s = process.argv[2] || "level";
console.log(s, isPalindrome(s) ? "是回文" : "不是回文");
