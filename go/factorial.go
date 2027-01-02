// 求 n 的阶乘。
//
// 用法:
//     go run factorial.go <非负整数>
package main

import (
	"fmt"
	"os"
	"strconv"
)

func factorial(n int) int {
	result := 1
	for i := 2; i <= n; i++ {
		result *= i
	}
	return result
}

func main() {
	if len(os.Args) != 2 {
		fmt.Printf("用法: %s <非负整数>\n", os.Args[0])
		os.Exit(1)
	}
	n, err := strconv.Atoi(os.Args[1])
	if err != nil || n < 0 {
		fmt.Println("请输入一个非负整数")
		os.Exit(1)
	}
	fmt.Println(factorial(n))
}
