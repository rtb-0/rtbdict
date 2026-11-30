package adproduct_test

import (
	"testing"

	"github.com/rtb-0/rtbdict/r0/dict/adproduct"
)

var sink string

func BenchmarkByID(b *testing.B) {
	for i := 0; i < b.N; i++ {
		sink = adproduct.ByID(17).R0Code()
	}
}

func BenchmarkByCattax(b *testing.B) {
	for i := 0; i < b.N; i++ {
		sink = adproduct.ByCattax(8, "1362").R0Code()
	}
}

func BenchmarkByKeyword(b *testing.B) {
	for i := 0; i < b.N; i++ {
		sink = adproduct.ByKeyword("Best ONLINE CASINO bonus").R0Code()
	}
}
