molecules = {
    "MolA": 2.5,
    "MolB": 1.8,
    "MolC": 3.2,
    "MolD": 0.9,
    "MolE": 2.0,
    "Molf": 5.0
    }
total = 0
count = 0
for mol, score in molecules.items():
    total += score
    count += 1
average = total/count
print('Average drug score:', average)
good = []
bad = []
for mol, score in molecules.items():
    if score >= average:
        good.append(mol)
    else:
        bad.append(mol)
print('Good candidates:', good)
print('Rejected candidates:', bad)
for mol, score in molecules.items():
    if score >= 3:
        print(mol, '- Strong candidate')
    elif score >= average:
        print(mol, '- Moderate candidate')
    else :
        print(mol, '- Weak candidate')
best_molecule = ''
highest_score = 0
for mol, score in molecules.items():
    if score > highest_score:
        best_molecule = mol
        highest_score = score
print("Best molecule:", best_molecule)



molecules = {
    "MolA": 2.5,
    "MolB": 1.2,
    "MolC": 3.8,
    "MolD": 0.7,
    "MolE": 2.9,
    "MolF": 1.5
}
total = 0
count = 0
for mol,score in molecules.items():
    total += 1
    count += 1
average = total/count
print ('Average score:', average)
strong = 0
moderate = 0
weak = 0
for mol,score in molecules.items():
    if score >= 3:
        strong += 1
        print(mol, '- strong candidate')
    elif 2 <= score < 3:
        moderate += 1
        print(mol, '- Moderate candidate')
    else:
        weak += 1 
        print('Weak:', count)
        print(mol, '- Weak candidate')
print("\nSummary:")
print("Strong:", strong)
print("Moderate:", moderate)
print("Weak:", weak)


best_molecule = ''
highest_score = 0
for mol, score in molecules.items():
    if score > highest_score:
        best_molecule = mol
        highest_score = score
print("Best molecule:", best_molecule)



molecules = {
    "MolA": 2.5,
    "MolB": 1.2,
    "MolC": 3.8
}
strong = []
moderate = []
weak = []

print(f'===DRUG SCREEENING REPORT===\n')

for mol, score in molecules.items():
    if score >=3:
        strong.append(mol)
    elif score >= 2:
        moderate.append(mol)
    else:
        weak.append(mol)
print('Strong candidates')
for mol in strong:
    print('-', mol)
print('\nModerate candidates')
for mol in moderate:
    print('-', mol)
print('\nWeak candidates')
for mol in weak:
    print('-', mol)
best = max(molecules, key=molecules.get)
print('\nBestmolecules:', best)



molecules = {
    "MolA": 1.5,
    "MolB": 2.3,
    "MolC": 3.1,
    "MolD": 2.8,
    "MolE": 0.9
}
sorted_molecules = sorted(molecules, key = molecules.get, reverse=True)
top3 = sorted_molecules[:3]
print('Top molecules:')
for mol in top3:
    print(mol, '-', molecules[mol])
    

molecules = {
    "MolA": 1.5,
    "MolB": 2.3,
    "MolC": 3.1,
    "MolD": 2.8,
    "MolE": 0.9
}
strong = []
moderate = []
weak = []
for mol, score in molecules.items():
    if score >= 3:
        strong.append(mol)
    elif score >= 2:
        moderate.append(mol)
    else:
        weak.append(mol)
sorted_molecueles = sorted(molecules, key=molecules.get, reverse=True)
top2 = sorted_molecules[:2]
print('=== DRUG SCREENING ===\n')
print('Top molecules')
for mol in top2:
    print(mol, '-', molecules[mol])
print('\nStrong candidates')
for mol in strong:
    print('-', mol)
print('\nModerate candidates')
for mol in moderate:
    print('-', mol)
print('\nweak candidates')
for mol in weak:
    print('-', mol)


