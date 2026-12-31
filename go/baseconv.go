// 进制转换（2-36 进制）。
//
// 用法:
//
//	go run baseconv.go 255 10 16   // ff
//	go run baseconv.go 1010 2 10   // 10
package main

import (
	"fmt"
	"os"
	"strconv"
)

func main() {
	if len(os.Args) != 4 {
		fmt.Println("用法: baseconv <数值> <源进制> <目标进制>")
		os.Exit(1)
	}
	src, err1 := strconv.Atoi(os.Args[2])
	dst, err2 := strconv.Atoi(os.Args[3])
	if err1 != nil || err2 != nil || src < 2 || src > 36 || dst < 2 || dst > 36 {
		fmt.Println("进制范围 2-36")
		os.Exit(1)
	}
	n, err := strconv.ParseInt(os.Args[1], src, 64)
	if err != nil {
		fmt.Println("数值与源进制不匹配")
		os.Exit(1)
	}
	fmt.Println(strconv.FormatInt(n, dst))
}
