// CSV 求和：对 CSV 里指定列的数值求和（跳过表头和非数值）。
//
// 运行：go run sum_csv.go <csv 文件> <列名>
package main

import (
	"encoding/csv"
	"fmt"
	"os"
	"strconv"
)

func main() {
	if len(os.Args) != 3 {
		fmt.Println("用法: sum_csv <csv 文件> <列名>")
		os.Exit(1)
	}
	f, err := os.Open(os.Args[1])
	if err != nil {
		fmt.Println("打开失败:", err)
		os.Exit(1)
	}
	defer f.Close()
	rows, err := csv.NewReader(f).ReadAll()
	if err != nil {
		fmt.Println("读取失败:", err)
		os.Exit(1)
	}
	idx := -1
	for i, h := range rows[0] {
		if h == os.Args[2] {
			idx = i
		}
	}
	if idx == -1 {
		fmt.Println("没有找到列:", os.Args[2])
		os.Exit(1)
	}
	total, count := 0.0, 0
	for _, row := range rows[1:] {
		if v, err := strconv.ParseFloat(row[idx], 64); err == nil {
			total += v
			count++
		}
	}
	fmt.Printf("列 %s：共 %d 行数值，总和 %v\n", os.Args[2], count, total)
}
