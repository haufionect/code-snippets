// FizzBuzz：3 的倍数打印 Fizz，5 的倍数打印 Buzz，都是打印 FizzBuzz
// 用法: go run fizzbuzz.go [n]
package main

import (
	"fmt"
	"os"
	"strconv"
)

func main() {
	n := 20
	if len(os.Args) > 1 {
		if v, err := strconv.Atoi(os.Args[1]); err == nil {
			n = v
		}
	}
	for i := 1; i <= n; i++ {
		switch {
		case i%15 == 0:
			fmt.Println("FizzBuzz")
		case i%3 == 0:
			fmt.Println("Fizz")
		case i%5 == 0:
			fmt.Println("Buzz")
		default:
			fmt.Println(i)
		}
	}
}
