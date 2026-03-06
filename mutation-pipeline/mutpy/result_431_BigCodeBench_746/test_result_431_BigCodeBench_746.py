from result_431_BigCodeBench_746 import task_func
import unittest
import pandas as pd
import numpy as np
from sklearn.linear_model import LinearRegression
class TestCases(unittest.TestCase):
    
    def lin_relation_1d(self, x, w0, w1):
        '''1-d linear relation for testing'''
        return w0 + w1*x
    
    def lin_relation_nd(self, row, w0, w):
        '''n-dimension linear relation for testing'''
        result = 0
        for i, x in enumerate(row.values):
            result += x * w[i]
        return w0 + result 
    def test_case_df(self):
        '''non DataFrame input'''
        df = 3
        target_column = 'test'
        self.assertRaises(Exception, task_func, df, target_column)
    def test_case_target_column(self):
        '''target column not in DataFrame'''
        rng = np.random.default_rng(seed=0)
        df = pd.DataFrame(rng.integers(0, 10, size=(5, 2)), columns=['test', 'python'])
        target_column = 'not'
        self.assertRaises(Exception, task_func, df, target_column)
    def test_case_empty_df(self):
        '''empty df as input'''
        df = pd.DataFrame(columns=['A', 'B'])
        target_column = 'A'
        self.assertRaises(Exception, task_func, df, target_column)
    
    def test_case_non_numeric_values(self):
        '''df not numeric'''
        data = {
            'A': [1, 2, 'test'],
            'B': [3, 3, 3]
        }
        df = pd.DataFrame(data)
        target_column = 'A'
        self.assertRaises(Exception, task_func, df, target_column)
    def test_case_1(self):
        '''prediction for one column'''
        rng = np.random.default_rng(seed=0)
        df = pd.DataFrame(rng.integers(0, 100, size=(1000, 1)), columns=list('A'))
        df['predict'] = df.apply(self.lin_relation_1d, args=(2, 4))
        model = task_func(df, 'predict')
        self.assertIsInstance(model, LinearRegression, "Returned value is not a LinearRegression model.")
        # make sure predictions work as expected
        pred = model.predict(df.drop('predict', axis=1))
        self.assertTrue(np.allclose(pred.tolist(), df['predict'].tolist()))
        # assert model params
        self.assertAlmostEqual(model.coef_[0], 4, places=4)
        self.assertAlmostEqual(model.intercept_, 2, places=4)
        
    def test_case_2(self):
        '''multiple column prediction'''
        rng = np.random.default_rng(seed=0)
        df = pd.DataFrame(rng.integers(0, 100, size=(1000, 5)), columns=list('ABCDE'))
        df['predict'] = df.apply(self.lin_relation_nd, axis=1, args=(4, [2.5, 5.8, 6, 4, -1]))
        model = task_func(df, 'predict')
        self.assertIsInstance(model, LinearRegression, "Returned value is not a LinearRegression model.")
        # make sure predictions work as expected
        pred = model.predict(df.drop('predict', axis=1))
        self.assertTrue(np.allclose(pred.tolist(), df['predict'].tolist()))
        # assert model params
        self.assertTrue(np.allclose(model.coef_, [2.5, 5.8, 6, 4, -1]))
        self.assertAlmostEqual(model.intercept_, 4, places=4)
    def test_case_3(self):
        '''test working target value --> with target value linear regression can't deliver good results'''
        rng = np.random.default_rng(seed=0)
        df = pd.DataFrame(rng.integers(0, 10, size=(1000, 1)), columns=list('A'))
        df['predict'] = df.apply(self.lin_relation_1d, args=(0, 2))
        model = task_func(df, 'predict', target_values=[1, 2, 4, 8])
        self.assertIsInstance(model, LinearRegression, "Returned value is not a LinearRegression model.")
        
        # make sure predictions work as expected
        masked_df = df.applymap(lambda x: x if x in [1, 2, 4, 8] else 0)
        masked_predict = masked_df['predict']
        pred = model.predict(masked_df.drop('predict', axis=1))
        self.assertTrue(not np.allclose(pred.tolist(), masked_predict.tolist()))
        # assert model params
        self.assertAlmostEqual(model.coef_[0], 0.2921456, places=2)
        self.assertAlmostEqual(model.intercept_, 0.81175, places=4)
        
    def test_case_4(self):
        '''df with constant values'''
        df = pd.DataFrame(np.full((10, 10), 3), columns=list('ABCDEFGHIJ'))
        model = task_func(df, 'J')
        self.assertTrue(all(coef == 0 for coef in model.coef_), "Model coefficients are not correct.")
        self.assertAlmostEqual(model.intercept_, 3, places=4)
    def test_case_5(self):
        '''df filled with random floats'''
        rng = np.random.default_rng(seed=0)
        df = pd.DataFrame(rng.random(size=(1000, 5)) * 10, columns=list('ABCDE'))
        df['predict'] = df.apply(self.lin_relation_nd, axis=1, args=(-1, [15, -4.8, 12, 40.2, -2]))
        model = task_func(df, 'predict')
        self.assertIsInstance(model, LinearRegression, "Returned value is not a LinearRegression model.")
        # make sure predictions work as expected
        pred = model.predict(df.drop('predict', axis=1))
        self.assertTrue(np.allclose(pred.tolist(), df['predict'].tolist()))
        # assert model params
        self.assertTrue(np.allclose(model.coef_, [15, -4.8, 12, 40.2, -2]))
        self.assertAlmostEqual(model.intercept_, -1, places=4)