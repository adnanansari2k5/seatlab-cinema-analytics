"""SeatLab: exact same-row group capacity, Python 3.10+, standard library."""
from itertools import product
from random import Random
import csv, re

def capacity(row,k):
    return sum(len(run)//k for run in re.findall('0+',row))

def oracle(row,k):
    if len(row)<k: return 0
    skip=oracle(row[1:],k)
    return max(skip,1+oracle(row[k:],k)) if row[:k]=='0'*k else skip

def layouts():
    for seed in range(500):
        rng=Random(seed)
        yield [''.join(rng.sample('1111110000',10)) for _ in range(10)]

if __name__=='__main__':
    for bits in product('01',repeat=10):
        row=''.join(bits)
        for k in (2,3,4):
            assert capacity(row,k)==oracle(row,k)
    samples=list(layouts())
    with open('layouts.csv','w',newline='') as f:
        writer=csv.writer(f)
        writer.writerow(['seed',*'ABCDEFGHIJ','pairs','trios','fours'])
        for seed,rows in enumerate(samples):
            assert all(row.count('0')==4 for row in rows)
            writer.writerow([seed,*rows,*[sum(capacity(row,k) for row in rows) for k in (2,3,4)]])
    counts=[sum(capacity(row,2) for row in rows) for rows in samples]
    print('3072 checks passed. First layout, mean, min, max:',counts[0],sum(counts)/500,min(counts),max(counts))
    print(samples[0])
