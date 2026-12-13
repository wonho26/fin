import unittest
from itertools import product
from search import METHODS, prefix, rabin_karp
from experiment import count

class TestSearch(unittest.TestCase):
    def test_exhaustive(self):
        def words(k):
            return [''.join(x) for n in range(k+1) for x in product('AB',repeat=n)]
        for t in words(7):
            for p in words(4):
                for f in METHODS.values():
                    self.assertEqual(f(t,p),t.find(p),(t,p,f))
    def test_overlap(self):
        self.assertEqual(prefix('ABABAC'),[0,0,1,2,3,0])
        for f in METHODS.values():
            self.assertEqual(f('ABABABAC','ABABAC'),2)
    def test_collision(self):
        stats = dict(hits=0,collisions=0)
        self.assertEqual(rabin_karp('CA','A',mod=2,stats=stats),1)
        self.assertEqual(stats,dict(hits=2,collisions=1))
    def test_counts(self):
        self.assertEqual(count('Naive','AAAAAAAA','AAAB')['search'],20)
        self.assertEqual(count('KMP','AAAAAAAA','AAAB')['search'],13)
        self.assertEqual(count('KMP','AAAAAAAA','AAAB')['prep'],5)
        self.assertEqual(count('RK','AAAAAAAA','AAAB')['search'],0)

if __name__=='__main__':
    unittest.main()
