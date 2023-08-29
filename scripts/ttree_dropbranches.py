import sys
from ROOT import *

filename = sys.argv[1] 
oldfile = TFile (filename);
oldtree = oldfile.Get("ntuple_THEORY")

deactivate = [
 "EventWeight_scale0505",
 "EventWeight_scale0510",
 "EventWeight_scale1005",
 "EventWeight_scale1020",
 "EventWeight_scale2010",
 "EventWeight_scale2020",
 "EventWeight_scaleME0505",
 "EventWeight_scaleME0510",
 "EventWeight_scaleME1005",
 "EventWeight_scaleME1020",
 "EventWeight_scaleME2010",
 "EventWeight_scaleME2020",
 "EventWeight_TheoryOtherVar1",
 "EventWeight_TheoryOtherVar2",
 "EventWeight_TheoryOtherVar3",
 "ChannelNumber",
 "RunNumber",
 "WeightEventsPU",
 "WeightEventselSF",
 "WeightEventsmuSF",
 "WeightEventsJVT",
 "WeightEventsbTag",
 "WeightEventsSF_global",
]

for b in deactivate:
    oldtree.SetBranchStatus(b, 0);

newfile = TFile(filename+"skim.root", "recreate")
newtree = oldtree.CloneTree()

newfile.Write()
