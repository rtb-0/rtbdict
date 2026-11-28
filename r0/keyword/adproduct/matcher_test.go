package adproduct

import "testing"

// Ids follow r0/datasets/adproduct/1.0.json: gam 17, bet 35, swp 36, tec 8.
func TestMatch(t *testing.T) {
	cases := []struct {
		in   string
		want int
	}{
		{"casino", 17},
		{"CASINO", 17},
		{"online casinos", 17},
		{"  online   casino  ", 17},
		{"sports betting", 35},
		{"free spins", 17},
		{"win an iphone", 36},
		{"iphone", 8},
		{"xcasino", 0},
		{"", 0},
		{"   ", 0},
		{"no such phrase", 0},
	}
	for _, tc := range cases {
		if got := Match(tc.in); got != tc.want {
			t.Errorf("Match(%q)=%d want %d", tc.in, got, tc.want)
		}
	}
}

func TestMatchLongInput(t *testing.T) {
	in := make([]byte, 300)
	for i := range in {
		in[i] = 'x'
	}
	copy(in[280:], []byte(" online casino"))
	if got := Match(string(in)); got != 17 {
		t.Fatalf("Match=%d want 17", got)
	}
}

func TestMatchAllocs(t *testing.T) {
	allocs := testing.AllocsPerRun(100, func() {
		_ = Match("ONLINE CASINO")
		_ = Match("win an iphone")
	})
	if allocs != 0 {
		t.Fatalf("allocs %v", allocs)
	}
}
