package adproduct_test

import (
	"testing"

	full "github.com/rtb-0/rtbdict/r0/dict/adproduct"
	"github.com/rtb-0/rtbdict/r0/lightdict/adproduct"
)

// TestSameAsDict checks that every light node carries the same data as dict/adproduct, without names on codes.
func TestSameAsDict(t *testing.T) {
	for id := 1; ; id++ {
		f, n := full.ByID(id), adproduct.ByID(id)
		if f == nil || n == nil {
			if f != nil || n != nil {
				t.Fatalf("id %d: dict %v light %v", id, f, n)
			}
			break
		}
		if n.R0Code() != f.R0Code() || n.Name() != f.Name() || n.Position() != f.Position() || n.Parent() != f.Parent() || len(n.Keywords()) != len(f.Keywords()) {
			t.Fatalf("id %d: %s differs", id, f.R0Code())
		}
		if len(n.IAB()) != len(f.IAB()) {
			t.Fatalf("%s: %d codes, dict has %d", f.R0Code(), len(n.IAB()), len(f.IAB()))
		}
		for i, code := range f.IAB() {
			if got := n.IAB()[i]; got.Cattax != code.Cattax || got.ID != code.ID {
				t.Fatalf("%s code %d: %v want %v", f.R0Code(), i, got, code)
			}
			if adproduct.ByCattax(code.Cattax, code.ID) != n {
				t.Fatalf("ByCattax(%d, %s)", code.Cattax, code.ID)
			}
		}
		for cattax := 0; cattax < 10; cattax++ {
			if len(n.IDs(cattax)) != len(f.IDs(cattax)) {
				t.Fatalf("%s IDs(%d)", f.R0Code(), cattax)
			}
		}
		if adproduct.ByR0Code(n.R0Code()) != n {
			t.Fatalf("ByR0Code(%s)", n.R0Code())
		}
	}
	if adproduct.ByKeyword("Best ONLINE CASINO bonus").R0Code() != "gam" || adproduct.ByKeyword("no such phrase") != nil {
		t.Fatal("keyword")
	}
	allocs := testing.AllocsPerRun(100, func() {
		_ = adproduct.ByCattax(8, "1362").IDs(8)
		_ = adproduct.ByKeyword("payday loans online").R0Code()
	})
	if allocs != 0 {
		t.Fatalf("allocs %v", allocs)
	}
}
