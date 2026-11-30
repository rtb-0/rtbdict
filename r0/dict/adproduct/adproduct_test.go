package adproduct_test

import (
	"encoding/json"
	"os"
	"path/filepath"
	"testing"

	"github.com/rtb-0/rtbdict/r0/dict/adproduct"
)

const verticals = 43

func TestFlat(t *testing.T) {
	codes := map[string]bool{}
	for id := 1; id <= verticals; id++ {
		n := adproduct.ByID(id)
		if n == nil || n.ID() != id || n.Position() != id {
			t.Fatalf("id %d: %+v", id, n)
		}
		if n.Parent() != 0 || n.Children() != nil {
			t.Errorf("%s is not a root leaf", n.R0Code())
		}
		if n.Name() == "" || n.Description() == "" || codes[n.R0Code()] {
			t.Errorf("%d: code %q name %q", id, n.R0Code(), n.Name())
		}
		codes[n.R0Code()] = true
		if adproduct.ByR0Code(n.R0Code()) != n {
			t.Errorf("ByR0Code(%s)", n.R0Code())
		}
		if n.R0Code() != "unc" && (len(n.IAB()) == 0 || len(n.Keywords()) == 0) {
			t.Errorf("%s has no iab codes or keywords", n.R0Code())
		}
	}
	if adproduct.ByID(0) != nil || adproduct.ByID(verticals+1) != nil {
		t.Fatal("ids out of range")
	}
	if unc := adproduct.ByR0Code("unc"); unc.ID() != verticals || unc.IAB() != nil {
		t.Fatalf("unc %+v", unc)
	}
}

func TestLookup(t *testing.T) {
	gam := adproduct.ByR0Code("gam")
	if gam == nil || gam.ID() != 17 || gam.Name() != "Gambling and Casino" {
		t.Fatalf("gam %+v", gam)
	}
	cases := []struct {
		cattax int
		id     string
		want   string
	}{
		{8, "1361", "gam"},   // Gambling
		{8, "1362", "gam"},   // Casinos
		{8, "1365", "gam"},   // Lottery
		{8, "1366", "bet"},   // Sports Betting
		{8, "1435", "bet"},   // Fantasy Sports
		{8, "1363", "swp"},   // Contests
		{8, "1309", "swp"},   // Online Surveys
		{8, "1449", "cry"},   // Cryptocurrency Exchanges
		{8, "1337", "bnk"},   // Banking
		{8, "1339", "bnk"},   // Credit Cards
		{8, "1349", "lon"},   // Payday and Emergency Loans
		{8, "1351", "inv"},   // Stocks and Investments
		{8, "1346", "ins"},   // Travel Insurance
		{8, "1255", "nut"},   // Weightloss Supplements
		{8, "1523", "nut"},   // Non-perscribed Performance Enhancers
		{8, "1521", "phr"},   // Doctor Perscribed Medicines
		{8, "1121", "vid"},   // Video Games and Consoles
		{8, "1118", "tec"},   // Tablets
		{8, "1000", "rsk"},   // Ad Safety Risk
		{8, "1262", "rsk"},   // Debated Sensitive Social Issue
		{3, "643", "lon"},    // Payday and Emergency Loans
		{3, "859", "ins"},    // Travel Insurance
		{3, "51", "evt"},     // Ticket Services; Coupe reuses 51 by mistake
		{3, "0", "spo"},      // Health and Fitness Apps as the dataset spells it
		{3, "10", "spo"},     // Health and Fitness Apps as the mappings spell it
		{3, "80DV7O", "fod"}, // HFSS, added in Ad Product 1.1
	}
	for _, tc := range cases {
		if got := adproduct.ByCattax(tc.cattax, tc.id).R0Code(); got != tc.want {
			t.Errorf("ByCattax(%d, %s)=%q want %q", tc.cattax, tc.id, got, tc.want)
		}
	}
	if adproduct.ByCattax(1, "IAB1") != nil || adproduct.ByCattax(8, "missing") != nil || adproduct.ByCattax(10, "1361") != nil {
		t.Fatal("missing lookup")
	}
	// Gambling keeps Casinos and Lottery; betting, contests, and giveaways have their own verticals.
	if ids := gam.IDs(8); len(ids) != 3 || ids[0] != "1361" || ids[1] != "1362" || ids[2] != "1365" || gam.IDs(3) != nil || gam.IDs(-1) != nil {
		t.Fatalf("gam ids %v", gam.IDs(8))
	}
	if !hasIAB(gam, 8, "1362", "Casinos") {
		t.Fatalf("gam iab %v", gam.IAB())
	}
}

func TestKeyword(t *testing.T) {
	cases := []struct {
		in, want string
	}{
		{"Gambling and Casino", "gam"},
		{"Best ONLINE CASINO bonus", "gam"},
		{"crypto casino with free spins", "gam"},
		{"live football betting odds", "bet"},
		{"Buy Bitcoin instantly", "cry"},
		{"payday loans online", "lon"},
		{"credit card with cashback", "bnk"},
		{"forex broker", "inv"},
		{"keto diet pills", "nut"},
		{"cheap flights to Rome", "tra"},
		{"win an iPhone 16", "swp"},
		{"smart tv deals", "tec"},
		{"dating app for singles", "dat"},
		{"fast vpn download", "sof"},
		{"car insurance quote", "ins"},
	}
	for _, tc := range cases {
		if got := adproduct.ByKeyword(tc.in).R0Code(); got != tc.want {
			t.Errorf("ByKeyword(%q)=%q want %q", tc.in, got, tc.want)
		}
	}
	if adproduct.ByKeyword("no such phrase") != nil {
		t.Fatal("miss")
	}
	allocs := testing.AllocsPerRun(100, func() {
		_ = adproduct.ByR0Code("gam").IAB()
		_ = adproduct.ByCattax(8, "1362").IDs(8)
		_ = adproduct.ByKeyword("Best ONLINE CASINO bonus").ID()
	})
	if allocs != 0 {
		t.Fatalf("allocs %v", allocs)
	}
}

// TestCoverage checks that every IAB Ad Product code resolves to a vertical.
func TestCoverage(t *testing.T) {
	for _, tc := range []struct {
		file   string
		cattax int
	}{
		{"1.0.json", 3},
		{"1.1.json", 3},
		{"2.0.json", 8},
	} {
		var walk func([]taxNode)
		n := 0
		walk = func(ns []taxNode) {
			for _, node := range ns {
				n++
				if adproduct.ByCattax(tc.cattax, node.ID) == nil {
					t.Errorf("%s: %s %s has no vertical", tc.file, node.ID, node.Name)
				}
				walk(node.Children)
			}
		}
		walk(readTax(t, tc.file))
		if n == 0 {
			t.Fatalf("%s is empty", tc.file)
		}
	}
}

type taxNode struct {
	ID       string    `json:"id"`
	Name     string    `json:"name"`
	Children []taxNode `json:"children"`
}

func readTax(t *testing.T, file string) []taxNode {
	t.Helper()
	body, err := os.ReadFile(filepath.Join("..", "..", "..", "iab", "datasets", "adproduct", file))
	if err != nil {
		t.Fatal(err)
	}
	var doc struct {
		Nodes []taxNode `json:"nodes"`
	}
	if err := json.Unmarshal(body, &doc); err != nil {
		t.Fatal(err)
	}
	return doc.Nodes
}

func hasIAB(n *adproduct.Node, cattax int, id, name string) bool {
	for _, code := range n.IAB() {
		if code.Cattax == cattax && code.ID == id && code.Name == name {
			return true
		}
	}
	return false
}
