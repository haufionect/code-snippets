// 查星期几：输入日期，输出它是星期几。
//
// 运行: node weekday.js [YYYY-MM-DD，默认今天]
const WEEKDAYS = ["星期日", "星期一", "星期二", "星期三", "星期四", "星期五", "星期六"];
const arg = process.argv[2];
const d = arg ? new Date(arg + "T00:00:00") : new Date();
if (Number.isNaN(d.getTime())) {
  console.log("日期格式错误，用 YYYY-MM-DD");
  process.exit(1);
}
const y = d.getFullYear();
const m = String(d.getMonth() + 1).padStart(2, "0");
const day = String(d.getDate()).padStart(2, "0");
console.log(`${y}-${m}-${day} 是${WEEKDAYS[d.getDay()]}`);
