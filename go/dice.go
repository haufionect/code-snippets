// 掷骰子：模拟掷 N 个 M 面骰子，输出每次点数和总和。
//
// 运行：go run dice.go [个数，默认 2] [面数，默认 6]
package main

import (
	"fmt"
	"math/rand"
	"os"
	"strconv"
	"time"
)

func main() {
	n, sides := 2, 6
	if len(os.Args) > 1 {
		if v, err := strconv.Atoi(os.Args[1]); err == nil && v > 0 {
			n = v
		}
	}
	if len(os.Args) > 2 {
		if v, err := strconv.Atoi(os.Args[2]); err == nil && v > 0 {
			sides = v
		}
	}
	rand.Seed(time.Now().UnixNano())
	rolls := make([]int, n)
	sum := 0
	for i := range rolls {
		rolls[i] = rand.Intn(sides) + 1
		sum += rolls[i]
	}
	fmt.Printf("掷出: %v，总和: %d\n", rolls, sum)
}
