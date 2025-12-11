numf=3.14
numstr="125"
numftoi=int(numf)
numstrtoi=int(numstr)
print(f"original float:{numf},converted:{numftoi},type={type(numftoi)}")
print(f"original string:{numstr},converted:{numstrtoi},type={type(numstrtoi)}")
numi=7
numstr="89.98"
numitof=float(numi)
numstrtof=float(numstr)
print(f"integer:{numi},converted:{numitof}")
print(f"string:{numstr},converted:{numstrtof}")
numi=189
numf=78.65
numlist=[1,2,3,4]
numitostr=str(numi)
numftostr=str(numf)
numlisttostr=str(numlist)
print(f"integer:{numi},converted:{numitostr}")
print(f"float:{numf},converted:{numftostr}")
print(f"list:{numlist},converted:{numlisttostr}")
