// 判断某年是不是闰年。
//
// 用法:
//     go run leap_year.go <年份>
package main

import (
	"fmt"
	"os"
	"strconv"
)

func isLeap(year int) bool {
	return year%4 == 0 && (year%100 != 0 || year%400 == 0)
}

func main() {
	if len(os.Args) != 2 {
		fmt.Printf("用法: %s <年份>\n", os.Args[0])
		os.Exit(1)
	}
	year, err := strconv.Atoi(os.Args[1])
	if err != nil {
		fmt.Println("请输入一个年份")
		os.Exit(1)
	}
	if isLeap(year) {
		fmt.Printf("%d 是闰年\n", year)
	} else {
		fmt.Printf("%d 不是闰年\n", year)
	}
}
