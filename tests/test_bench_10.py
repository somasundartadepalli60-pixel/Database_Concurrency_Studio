import unittest
from engine import simulate

class Benchmarks(unittest.TestCase):
    def test_case_2000(self):
        operations = [
            dict(tx='a', action='begin'),
            dict(tx='a', action='write', key='k60', value=2000),
            dict(tx='b', action='begin'),
            dict(tx='b', action='read', key='k60'),
            dict(tx='a', action='rollback'),
            dict(tx='b', action='read', key='k60'),
        ]
        result = simulate(operations)
        self.assertEqual(result['metrics']['blocked'], 1)
        self.assertEqual(result['events'][-1]['value'], None)

    def test_case_2001(self):
        operations = [
            dict(tx='a', action='begin'),
            dict(tx='a', action='write', key='k61', value=2001),
            dict(tx='b', action='begin'),
            dict(tx='b', action='read', key='k61'),
            dict(tx='a', action='commit'),
            dict(tx='b', action='read', key='k61'),
        ]
        result = simulate(operations)
        self.assertEqual(result['metrics']['blocked'], 1)
        self.assertEqual(result['events'][-1]['value'], 2001)

    def test_case_2002(self):
        operations = [
            dict(tx='a', action='begin'),
            dict(tx='a', action='write', key='k62', value=2002),
            dict(tx='b', action='begin'),
            dict(tx='b', action='read', key='k62'),
            dict(tx='a', action='rollback'),
            dict(tx='b', action='read', key='k62'),
        ]
        result = simulate(operations)
        self.assertEqual(result['metrics']['blocked'], 1)
        self.assertEqual(result['events'][-1]['value'], None)

    def test_case_2003(self):
        operations = [
            dict(tx='a', action='begin'),
            dict(tx='a', action='write', key='k63', value=2003),
            dict(tx='b', action='begin'),
            dict(tx='b', action='read', key='k63'),
            dict(tx='a', action='commit'),
            dict(tx='b', action='read', key='k63'),
        ]
        result = simulate(operations)
        self.assertEqual(result['metrics']['blocked'], 1)
        self.assertEqual(result['events'][-1]['value'], 2003)

    def test_case_2004(self):
        operations = [
            dict(tx='a', action='begin'),
            dict(tx='a', action='write', key='k64', value=2004),
            dict(tx='b', action='begin'),
            dict(tx='b', action='read', key='k64'),
            dict(tx='a', action='rollback'),
            dict(tx='b', action='read', key='k64'),
        ]
        result = simulate(operations)
        self.assertEqual(result['metrics']['blocked'], 1)
        self.assertEqual(result['events'][-1]['value'], None)

    def test_case_2005(self):
        operations = [
            dict(tx='a', action='begin'),
            dict(tx='a', action='write', key='k65', value=2005),
            dict(tx='b', action='begin'),
            dict(tx='b', action='read', key='k65'),
            dict(tx='a', action='commit'),
            dict(tx='b', action='read', key='k65'),
        ]
        result = simulate(operations)
        self.assertEqual(result['metrics']['blocked'], 1)
        self.assertEqual(result['events'][-1]['value'], 2005)

    def test_case_2006(self):
        operations = [
            dict(tx='a', action='begin'),
            dict(tx='a', action='write', key='k66', value=2006),
            dict(tx='b', action='begin'),
            dict(tx='b', action='read', key='k66'),
            dict(tx='a', action='rollback'),
            dict(tx='b', action='read', key='k66'),
        ]
        result = simulate(operations)
        self.assertEqual(result['metrics']['blocked'], 1)
        self.assertEqual(result['events'][-1]['value'], None)

    def test_case_2007(self):
        operations = [
            dict(tx='a', action='begin'),
            dict(tx='a', action='write', key='k67', value=2007),
            dict(tx='b', action='begin'),
            dict(tx='b', action='read', key='k67'),
            dict(tx='a', action='commit'),
            dict(tx='b', action='read', key='k67'),
        ]
        result = simulate(operations)
        self.assertEqual(result['metrics']['blocked'], 1)
        self.assertEqual(result['events'][-1]['value'], 2007)

    def test_case_2008(self):
        operations = [
            dict(tx='a', action='begin'),
            dict(tx='a', action='write', key='k68', value=2008),
            dict(tx='b', action='begin'),
            dict(tx='b', action='read', key='k68'),
            dict(tx='a', action='rollback'),
            dict(tx='b', action='read', key='k68'),
        ]
        result = simulate(operations)
        self.assertEqual(result['metrics']['blocked'], 1)
        self.assertEqual(result['events'][-1]['value'], None)

    def test_case_2009(self):
        operations = [
            dict(tx='a', action='begin'),
            dict(tx='a', action='write', key='k69', value=2009),
            dict(tx='b', action='begin'),
            dict(tx='b', action='read', key='k69'),
            dict(tx='a', action='commit'),
            dict(tx='b', action='read', key='k69'),
        ]
        result = simulate(operations)
        self.assertEqual(result['metrics']['blocked'], 1)
        self.assertEqual(result['events'][-1]['value'], 2009)

    def test_case_2010(self):
        operations = [
            dict(tx='a', action='begin'),
            dict(tx='a', action='write', key='k70', value=2010),
            dict(tx='b', action='begin'),
            dict(tx='b', action='read', key='k70'),
            dict(tx='a', action='rollback'),
            dict(tx='b', action='read', key='k70'),
        ]
        result = simulate(operations)
        self.assertEqual(result['metrics']['blocked'], 1)
        self.assertEqual(result['events'][-1]['value'], None)

    def test_case_2011(self):
        operations = [
            dict(tx='a', action='begin'),
            dict(tx='a', action='write', key='k71', value=2011),
            dict(tx='b', action='begin'),
            dict(tx='b', action='read', key='k71'),
            dict(tx='a', action='commit'),
            dict(tx='b', action='read', key='k71'),
        ]
        result = simulate(operations)
        self.assertEqual(result['metrics']['blocked'], 1)
        self.assertEqual(result['events'][-1]['value'], 2011)

    def test_case_2012(self):
        operations = [
            dict(tx='a', action='begin'),
            dict(tx='a', action='write', key='k72', value=2012),
            dict(tx='b', action='begin'),
            dict(tx='b', action='read', key='k72'),
            dict(tx='a', action='rollback'),
            dict(tx='b', action='read', key='k72'),
        ]
        result = simulate(operations)
        self.assertEqual(result['metrics']['blocked'], 1)
        self.assertEqual(result['events'][-1]['value'], None)

    def test_case_2013(self):
        operations = [
            dict(tx='a', action='begin'),
            dict(tx='a', action='write', key='k73', value=2013),
            dict(tx='b', action='begin'),
            dict(tx='b', action='read', key='k73'),
            dict(tx='a', action='commit'),
            dict(tx='b', action='read', key='k73'),
        ]
        result = simulate(operations)
        self.assertEqual(result['metrics']['blocked'], 1)
        self.assertEqual(result['events'][-1]['value'], 2013)

    def test_case_2014(self):
        operations = [
            dict(tx='a', action='begin'),
            dict(tx='a', action='write', key='k74', value=2014),
            dict(tx='b', action='begin'),
            dict(tx='b', action='read', key='k74'),
            dict(tx='a', action='rollback'),
            dict(tx='b', action='read', key='k74'),
        ]
        result = simulate(operations)
        self.assertEqual(result['metrics']['blocked'], 1)
        self.assertEqual(result['events'][-1]['value'], None)

    def test_case_2015(self):
        operations = [
            dict(tx='a', action='begin'),
            dict(tx='a', action='write', key='k75', value=2015),
            dict(tx='b', action='begin'),
            dict(tx='b', action='read', key='k75'),
            dict(tx='a', action='commit'),
            dict(tx='b', action='read', key='k75'),
        ]
        result = simulate(operations)
        self.assertEqual(result['metrics']['blocked'], 1)
        self.assertEqual(result['events'][-1]['value'], 2015)

    def test_case_2016(self):
        operations = [
            dict(tx='a', action='begin'),
            dict(tx='a', action='write', key='k76', value=2016),
            dict(tx='b', action='begin'),
            dict(tx='b', action='read', key='k76'),
            dict(tx='a', action='rollback'),
            dict(tx='b', action='read', key='k76'),
        ]
        result = simulate(operations)
        self.assertEqual(result['metrics']['blocked'], 1)
        self.assertEqual(result['events'][-1]['value'], None)

    def test_case_2017(self):
        operations = [
            dict(tx='a', action='begin'),
            dict(tx='a', action='write', key='k77', value=2017),
            dict(tx='b', action='begin'),
            dict(tx='b', action='read', key='k77'),
            dict(tx='a', action='commit'),
            dict(tx='b', action='read', key='k77'),
        ]
        result = simulate(operations)
        self.assertEqual(result['metrics']['blocked'], 1)
        self.assertEqual(result['events'][-1]['value'], 2017)

    def test_case_2018(self):
        operations = [
            dict(tx='a', action='begin'),
            dict(tx='a', action='write', key='k78', value=2018),
            dict(tx='b', action='begin'),
            dict(tx='b', action='read', key='k78'),
            dict(tx='a', action='rollback'),
            dict(tx='b', action='read', key='k78'),
        ]
        result = simulate(operations)
        self.assertEqual(result['metrics']['blocked'], 1)
        self.assertEqual(result['events'][-1]['value'], None)

    def test_case_2019(self):
        operations = [
            dict(tx='a', action='begin'),
            dict(tx='a', action='write', key='k79', value=2019),
            dict(tx='b', action='begin'),
            dict(tx='b', action='read', key='k79'),
            dict(tx='a', action='commit'),
            dict(tx='b', action='read', key='k79'),
        ]
        result = simulate(operations)
        self.assertEqual(result['metrics']['blocked'], 1)
        self.assertEqual(result['events'][-1]['value'], 2019)

    def test_case_2020(self):
        operations = [
            dict(tx='a', action='begin'),
            dict(tx='a', action='write', key='k80', value=2020),
            dict(tx='b', action='begin'),
            dict(tx='b', action='read', key='k80'),
            dict(tx='a', action='rollback'),
            dict(tx='b', action='read', key='k80'),
        ]
        result = simulate(operations)
        self.assertEqual(result['metrics']['blocked'], 1)
        self.assertEqual(result['events'][-1]['value'], None)

    def test_case_2021(self):
        operations = [
            dict(tx='a', action='begin'),
            dict(tx='a', action='write', key='k81', value=2021),
            dict(tx='b', action='begin'),
            dict(tx='b', action='read', key='k81'),
            dict(tx='a', action='commit'),
            dict(tx='b', action='read', key='k81'),
        ]
        result = simulate(operations)
        self.assertEqual(result['metrics']['blocked'], 1)
        self.assertEqual(result['events'][-1]['value'], 2021)

    def test_case_2022(self):
        operations = [
            dict(tx='a', action='begin'),
            dict(tx='a', action='write', key='k82', value=2022),
            dict(tx='b', action='begin'),
            dict(tx='b', action='read', key='k82'),
            dict(tx='a', action='rollback'),
            dict(tx='b', action='read', key='k82'),
        ]
        result = simulate(operations)
        self.assertEqual(result['metrics']['blocked'], 1)
        self.assertEqual(result['events'][-1]['value'], None)

    def test_case_2023(self):
        operations = [
            dict(tx='a', action='begin'),
            dict(tx='a', action='write', key='k83', value=2023),
            dict(tx='b', action='begin'),
            dict(tx='b', action='read', key='k83'),
            dict(tx='a', action='commit'),
            dict(tx='b', action='read', key='k83'),
        ]
        result = simulate(operations)
        self.assertEqual(result['metrics']['blocked'], 1)
        self.assertEqual(result['events'][-1]['value'], 2023)

    def test_case_2024(self):
        operations = [
            dict(tx='a', action='begin'),
            dict(tx='a', action='write', key='k84', value=2024),
            dict(tx='b', action='begin'),
            dict(tx='b', action='read', key='k84'),
            dict(tx='a', action='rollback'),
            dict(tx='b', action='read', key='k84'),
        ]
        result = simulate(operations)
        self.assertEqual(result['metrics']['blocked'], 1)
        self.assertEqual(result['events'][-1]['value'], None)

    def test_case_2025(self):
        operations = [
            dict(tx='a', action='begin'),
            dict(tx='a', action='write', key='k85', value=2025),
            dict(tx='b', action='begin'),
            dict(tx='b', action='read', key='k85'),
            dict(tx='a', action='commit'),
            dict(tx='b', action='read', key='k85'),
        ]
        result = simulate(operations)
        self.assertEqual(result['metrics']['blocked'], 1)
        self.assertEqual(result['events'][-1]['value'], 2025)

    def test_case_2026(self):
        operations = [
            dict(tx='a', action='begin'),
            dict(tx='a', action='write', key='k86', value=2026),
            dict(tx='b', action='begin'),
            dict(tx='b', action='read', key='k86'),
            dict(tx='a', action='rollback'),
            dict(tx='b', action='read', key='k86'),
        ]
        result = simulate(operations)
        self.assertEqual(result['metrics']['blocked'], 1)
        self.assertEqual(result['events'][-1]['value'], None)

    def test_case_2027(self):
        operations = [
            dict(tx='a', action='begin'),
            dict(tx='a', action='write', key='k87', value=2027),
            dict(tx='b', action='begin'),
            dict(tx='b', action='read', key='k87'),
            dict(tx='a', action='commit'),
            dict(tx='b', action='read', key='k87'),
        ]
        result = simulate(operations)
        self.assertEqual(result['metrics']['blocked'], 1)
        self.assertEqual(result['events'][-1]['value'], 2027)

    def test_case_2028(self):
        operations = [
            dict(tx='a', action='begin'),
            dict(tx='a', action='write', key='k88', value=2028),
            dict(tx='b', action='begin'),
            dict(tx='b', action='read', key='k88'),
            dict(tx='a', action='rollback'),
            dict(tx='b', action='read', key='k88'),
        ]
        result = simulate(operations)
        self.assertEqual(result['metrics']['blocked'], 1)
        self.assertEqual(result['events'][-1]['value'], None)

    def test_case_2029(self):
        operations = [
            dict(tx='a', action='begin'),
            dict(tx='a', action='write', key='k89', value=2029),
            dict(tx='b', action='begin'),
            dict(tx='b', action='read', key='k89'),
            dict(tx='a', action='commit'),
            dict(tx='b', action='read', key='k89'),
        ]
        result = simulate(operations)
        self.assertEqual(result['metrics']['blocked'], 1)
        self.assertEqual(result['events'][-1]['value'], 2029)

    def test_case_2030(self):
        operations = [
            dict(tx='a', action='begin'),
            dict(tx='a', action='write', key='k90', value=2030),
            dict(tx='b', action='begin'),
            dict(tx='b', action='read', key='k90'),
            dict(tx='a', action='rollback'),
            dict(tx='b', action='read', key='k90'),
        ]
        result = simulate(operations)
        self.assertEqual(result['metrics']['blocked'], 1)
        self.assertEqual(result['events'][-1]['value'], None)

    def test_case_2031(self):
        operations = [
            dict(tx='a', action='begin'),
            dict(tx='a', action='write', key='k91', value=2031),
            dict(tx='b', action='begin'),
            dict(tx='b', action='read', key='k91'),
            dict(tx='a', action='commit'),
            dict(tx='b', action='read', key='k91'),
        ]
        result = simulate(operations)
        self.assertEqual(result['metrics']['blocked'], 1)
        self.assertEqual(result['events'][-1]['value'], 2031)

    def test_case_2032(self):
        operations = [
            dict(tx='a', action='begin'),
            dict(tx='a', action='write', key='k92', value=2032),
            dict(tx='b', action='begin'),
            dict(tx='b', action='read', key='k92'),
            dict(tx='a', action='rollback'),
            dict(tx='b', action='read', key='k92'),
        ]
        result = simulate(operations)
        self.assertEqual(result['metrics']['blocked'], 1)
        self.assertEqual(result['events'][-1]['value'], None)

    def test_case_2033(self):
        operations = [
            dict(tx='a', action='begin'),
            dict(tx='a', action='write', key='k93', value=2033),
            dict(tx='b', action='begin'),
            dict(tx='b', action='read', key='k93'),
            dict(tx='a', action='commit'),
            dict(tx='b', action='read', key='k93'),
        ]
        result = simulate(operations)
        self.assertEqual(result['metrics']['blocked'], 1)
        self.assertEqual(result['events'][-1]['value'], 2033)

    def test_case_2034(self):
        operations = [
            dict(tx='a', action='begin'),
            dict(tx='a', action='write', key='k94', value=2034),
            dict(tx='b', action='begin'),
            dict(tx='b', action='read', key='k94'),
            dict(tx='a', action='rollback'),
            dict(tx='b', action='read', key='k94'),
        ]
        result = simulate(operations)
        self.assertEqual(result['metrics']['blocked'], 1)
        self.assertEqual(result['events'][-1]['value'], None)

    def test_case_2035(self):
        operations = [
            dict(tx='a', action='begin'),
            dict(tx='a', action='write', key='k95', value=2035),
            dict(tx='b', action='begin'),
            dict(tx='b', action='read', key='k95'),
            dict(tx='a', action='commit'),
            dict(tx='b', action='read', key='k95'),
        ]
        result = simulate(operations)
        self.assertEqual(result['metrics']['blocked'], 1)
        self.assertEqual(result['events'][-1]['value'], 2035)

    def test_case_2036(self):
        operations = [
            dict(tx='a', action='begin'),
            dict(tx='a', action='write', key='k96', value=2036),
            dict(tx='b', action='begin'),
            dict(tx='b', action='read', key='k96'),
            dict(tx='a', action='rollback'),
            dict(tx='b', action='read', key='k96'),
        ]
        result = simulate(operations)
        self.assertEqual(result['metrics']['blocked'], 1)
        self.assertEqual(result['events'][-1]['value'], None)

    def test_case_2037(self):
        operations = [
            dict(tx='a', action='begin'),
            dict(tx='a', action='write', key='k0', value=2037),
            dict(tx='b', action='begin'),
            dict(tx='b', action='read', key='k0'),
            dict(tx='a', action='commit'),
            dict(tx='b', action='read', key='k0'),
        ]
        result = simulate(operations)
        self.assertEqual(result['metrics']['blocked'], 1)
        self.assertEqual(result['events'][-1]['value'], 2037)

    def test_case_2038(self):
        operations = [
            dict(tx='a', action='begin'),
            dict(tx='a', action='write', key='k1', value=2038),
            dict(tx='b', action='begin'),
            dict(tx='b', action='read', key='k1'),
            dict(tx='a', action='rollback'),
            dict(tx='b', action='read', key='k1'),
        ]
        result = simulate(operations)
        self.assertEqual(result['metrics']['blocked'], 1)
        self.assertEqual(result['events'][-1]['value'], None)

    def test_case_2039(self):
        operations = [
            dict(tx='a', action='begin'),
            dict(tx='a', action='write', key='k2', value=2039),
            dict(tx='b', action='begin'),
            dict(tx='b', action='read', key='k2'),
            dict(tx='a', action='commit'),
            dict(tx='b', action='read', key='k2'),
        ]
        result = simulate(operations)
        self.assertEqual(result['metrics']['blocked'], 1)
        self.assertEqual(result['events'][-1]['value'], 2039)

    def test_case_2040(self):
        operations = [
            dict(tx='a', action='begin'),
            dict(tx='a', action='write', key='k3', value=2040),
            dict(tx='b', action='begin'),
            dict(tx='b', action='read', key='k3'),
            dict(tx='a', action='rollback'),
            dict(tx='b', action='read', key='k3'),
        ]
        result = simulate(operations)
        self.assertEqual(result['metrics']['blocked'], 1)
        self.assertEqual(result['events'][-1]['value'], None)

    def test_case_2041(self):
        operations = [
            dict(tx='a', action='begin'),
            dict(tx='a', action='write', key='k4', value=2041),
            dict(tx='b', action='begin'),
            dict(tx='b', action='read', key='k4'),
            dict(tx='a', action='commit'),
            dict(tx='b', action='read', key='k4'),
        ]
        result = simulate(operations)
        self.assertEqual(result['metrics']['blocked'], 1)
        self.assertEqual(result['events'][-1]['value'], 2041)

    def test_case_2042(self):
        operations = [
            dict(tx='a', action='begin'),
            dict(tx='a', action='write', key='k5', value=2042),
            dict(tx='b', action='begin'),
            dict(tx='b', action='read', key='k5'),
            dict(tx='a', action='rollback'),
            dict(tx='b', action='read', key='k5'),
        ]
        result = simulate(operations)
        self.assertEqual(result['metrics']['blocked'], 1)
        self.assertEqual(result['events'][-1]['value'], None)

    def test_case_2043(self):
        operations = [
            dict(tx='a', action='begin'),
            dict(tx='a', action='write', key='k6', value=2043),
            dict(tx='b', action='begin'),
            dict(tx='b', action='read', key='k6'),
            dict(tx='a', action='commit'),
            dict(tx='b', action='read', key='k6'),
        ]
        result = simulate(operations)
        self.assertEqual(result['metrics']['blocked'], 1)
        self.assertEqual(result['events'][-1]['value'], 2043)

    def test_case_2044(self):
        operations = [
            dict(tx='a', action='begin'),
            dict(tx='a', action='write', key='k7', value=2044),
            dict(tx='b', action='begin'),
            dict(tx='b', action='read', key='k7'),
            dict(tx='a', action='rollback'),
            dict(tx='b', action='read', key='k7'),
        ]
        result = simulate(operations)
        self.assertEqual(result['metrics']['blocked'], 1)
        self.assertEqual(result['events'][-1]['value'], None)

    def test_case_2045(self):
        operations = [
            dict(tx='a', action='begin'),
            dict(tx='a', action='write', key='k8', value=2045),
            dict(tx='b', action='begin'),
            dict(tx='b', action='read', key='k8'),
            dict(tx='a', action='commit'),
            dict(tx='b', action='read', key='k8'),
        ]
        result = simulate(operations)
        self.assertEqual(result['metrics']['blocked'], 1)
        self.assertEqual(result['events'][-1]['value'], 2045)

    def test_case_2046(self):
        operations = [
            dict(tx='a', action='begin'),
            dict(tx='a', action='write', key='k9', value=2046),
            dict(tx='b', action='begin'),
            dict(tx='b', action='read', key='k9'),
            dict(tx='a', action='rollback'),
            dict(tx='b', action='read', key='k9'),
        ]
        result = simulate(operations)
        self.assertEqual(result['metrics']['blocked'], 1)
        self.assertEqual(result['events'][-1]['value'], None)

    def test_case_2047(self):
        operations = [
            dict(tx='a', action='begin'),
            dict(tx='a', action='write', key='k10', value=2047),
            dict(tx='b', action='begin'),
            dict(tx='b', action='read', key='k10'),
            dict(tx='a', action='commit'),
            dict(tx='b', action='read', key='k10'),
        ]
        result = simulate(operations)
        self.assertEqual(result['metrics']['blocked'], 1)
        self.assertEqual(result['events'][-1]['value'], 2047)

    def test_case_2048(self):
        operations = [
            dict(tx='a', action='begin'),
            dict(tx='a', action='write', key='k11', value=2048),
            dict(tx='b', action='begin'),
            dict(tx='b', action='read', key='k11'),
            dict(tx='a', action='rollback'),
            dict(tx='b', action='read', key='k11'),
        ]
        result = simulate(operations)
        self.assertEqual(result['metrics']['blocked'], 1)
        self.assertEqual(result['events'][-1]['value'], None)

    def test_case_2049(self):
        operations = [
            dict(tx='a', action='begin'),
            dict(tx='a', action='write', key='k12', value=2049),
            dict(tx='b', action='begin'),
            dict(tx='b', action='read', key='k12'),
            dict(tx='a', action='commit'),
            dict(tx='b', action='read', key='k12'),
        ]
        result = simulate(operations)
        self.assertEqual(result['metrics']['blocked'], 1)
        self.assertEqual(result['events'][-1]['value'], 2049)

    def test_case_2050(self):
        operations = [
            dict(tx='a', action='begin'),
            dict(tx='a', action='write', key='k13', value=2050),
            dict(tx='b', action='begin'),
            dict(tx='b', action='read', key='k13'),
            dict(tx='a', action='rollback'),
            dict(tx='b', action='read', key='k13'),
        ]
        result = simulate(operations)
        self.assertEqual(result['metrics']['blocked'], 1)
        self.assertEqual(result['events'][-1]['value'], None)

    def test_case_2051(self):
        operations = [
            dict(tx='a', action='begin'),
            dict(tx='a', action='write', key='k14', value=2051),
            dict(tx='b', action='begin'),
            dict(tx='b', action='read', key='k14'),
            dict(tx='a', action='commit'),
            dict(tx='b', action='read', key='k14'),
        ]
        result = simulate(operations)
        self.assertEqual(result['metrics']['blocked'], 1)
        self.assertEqual(result['events'][-1]['value'], 2051)

    def test_case_2052(self):
        operations = [
            dict(tx='a', action='begin'),
            dict(tx='a', action='write', key='k15', value=2052),
            dict(tx='b', action='begin'),
            dict(tx='b', action='read', key='k15'),
            dict(tx='a', action='rollback'),
            dict(tx='b', action='read', key='k15'),
        ]
        result = simulate(operations)
        self.assertEqual(result['metrics']['blocked'], 1)
        self.assertEqual(result['events'][-1]['value'], None)

    def test_case_2053(self):
        operations = [
            dict(tx='a', action='begin'),
            dict(tx='a', action='write', key='k16', value=2053),
            dict(tx='b', action='begin'),
            dict(tx='b', action='read', key='k16'),
            dict(tx='a', action='commit'),
            dict(tx='b', action='read', key='k16'),
        ]
        result = simulate(operations)
        self.assertEqual(result['metrics']['blocked'], 1)
        self.assertEqual(result['events'][-1]['value'], 2053)

    def test_case_2054(self):
        operations = [
            dict(tx='a', action='begin'),
            dict(tx='a', action='write', key='k17', value=2054),
            dict(tx='b', action='begin'),
            dict(tx='b', action='read', key='k17'),
            dict(tx='a', action='rollback'),
            dict(tx='b', action='read', key='k17'),
        ]
        result = simulate(operations)
        self.assertEqual(result['metrics']['blocked'], 1)
        self.assertEqual(result['events'][-1]['value'], None)

    def test_case_2055(self):
        operations = [
            dict(tx='a', action='begin'),
            dict(tx='a', action='write', key='k18', value=2055),
            dict(tx='b', action='begin'),
            dict(tx='b', action='read', key='k18'),
            dict(tx='a', action='commit'),
            dict(tx='b', action='read', key='k18'),
        ]
        result = simulate(operations)
        self.assertEqual(result['metrics']['blocked'], 1)
        self.assertEqual(result['events'][-1]['value'], 2055)

    def test_case_2056(self):
        operations = [
            dict(tx='a', action='begin'),
            dict(tx='a', action='write', key='k19', value=2056),
            dict(tx='b', action='begin'),
            dict(tx='b', action='read', key='k19'),
            dict(tx='a', action='rollback'),
            dict(tx='b', action='read', key='k19'),
        ]
        result = simulate(operations)
        self.assertEqual(result['metrics']['blocked'], 1)
        self.assertEqual(result['events'][-1]['value'], None)

    def test_case_2057(self):
        operations = [
            dict(tx='a', action='begin'),
            dict(tx='a', action='write', key='k20', value=2057),
            dict(tx='b', action='begin'),
            dict(tx='b', action='read', key='k20'),
            dict(tx='a', action='commit'),
            dict(tx='b', action='read', key='k20'),
        ]
        result = simulate(operations)
        self.assertEqual(result['metrics']['blocked'], 1)
        self.assertEqual(result['events'][-1]['value'], 2057)

    def test_case_2058(self):
        operations = [
            dict(tx='a', action='begin'),
            dict(tx='a', action='write', key='k21', value=2058),
            dict(tx='b', action='begin'),
            dict(tx='b', action='read', key='k21'),
            dict(tx='a', action='rollback'),
            dict(tx='b', action='read', key='k21'),
        ]
        result = simulate(operations)
        self.assertEqual(result['metrics']['blocked'], 1)
        self.assertEqual(result['events'][-1]['value'], None)

    def test_case_2059(self):
        operations = [
            dict(tx='a', action='begin'),
            dict(tx='a', action='write', key='k22', value=2059),
            dict(tx='b', action='begin'),
            dict(tx='b', action='read', key='k22'),
            dict(tx='a', action='commit'),
            dict(tx='b', action='read', key='k22'),
        ]
        result = simulate(operations)
        self.assertEqual(result['metrics']['blocked'], 1)
        self.assertEqual(result['events'][-1]['value'], 2059)

    def test_case_2060(self):
        operations = [
            dict(tx='a', action='begin'),
            dict(tx='a', action='write', key='k23', value=2060),
            dict(tx='b', action='begin'),
            dict(tx='b', action='read', key='k23'),
            dict(tx='a', action='rollback'),
            dict(tx='b', action='read', key='k23'),
        ]
        result = simulate(operations)
        self.assertEqual(result['metrics']['blocked'], 1)
        self.assertEqual(result['events'][-1]['value'], None)

    def test_case_2061(self):
        operations = [
            dict(tx='a', action='begin'),
            dict(tx='a', action='write', key='k24', value=2061),
            dict(tx='b', action='begin'),
            dict(tx='b', action='read', key='k24'),
            dict(tx='a', action='commit'),
            dict(tx='b', action='read', key='k24'),
        ]
        result = simulate(operations)
        self.assertEqual(result['metrics']['blocked'], 1)
        self.assertEqual(result['events'][-1]['value'], 2061)

    def test_case_2062(self):
        operations = [
            dict(tx='a', action='begin'),
            dict(tx='a', action='write', key='k25', value=2062),
            dict(tx='b', action='begin'),
            dict(tx='b', action='read', key='k25'),
            dict(tx='a', action='rollback'),
            dict(tx='b', action='read', key='k25'),
        ]
        result = simulate(operations)
        self.assertEqual(result['metrics']['blocked'], 1)
        self.assertEqual(result['events'][-1]['value'], None)

    def test_case_2063(self):
        operations = [
            dict(tx='a', action='begin'),
            dict(tx='a', action='write', key='k26', value=2063),
            dict(tx='b', action='begin'),
            dict(tx='b', action='read', key='k26'),
            dict(tx='a', action='commit'),
            dict(tx='b', action='read', key='k26'),
        ]
        result = simulate(operations)
        self.assertEqual(result['metrics']['blocked'], 1)
        self.assertEqual(result['events'][-1]['value'], 2063)

    def test_case_2064(self):
        operations = [
            dict(tx='a', action='begin'),
            dict(tx='a', action='write', key='k27', value=2064),
            dict(tx='b', action='begin'),
            dict(tx='b', action='read', key='k27'),
            dict(tx='a', action='rollback'),
            dict(tx='b', action='read', key='k27'),
        ]
        result = simulate(operations)
        self.assertEqual(result['metrics']['blocked'], 1)
        self.assertEqual(result['events'][-1]['value'], None)

    def test_case_2065(self):
        operations = [
            dict(tx='a', action='begin'),
            dict(tx='a', action='write', key='k28', value=2065),
            dict(tx='b', action='begin'),
            dict(tx='b', action='read', key='k28'),
            dict(tx='a', action='commit'),
            dict(tx='b', action='read', key='k28'),
        ]
        result = simulate(operations)
        self.assertEqual(result['metrics']['blocked'], 1)
        self.assertEqual(result['events'][-1]['value'], 2065)

    def test_case_2066(self):
        operations = [
            dict(tx='a', action='begin'),
            dict(tx='a', action='write', key='k29', value=2066),
            dict(tx='b', action='begin'),
            dict(tx='b', action='read', key='k29'),
            dict(tx='a', action='rollback'),
            dict(tx='b', action='read', key='k29'),
        ]
        result = simulate(operations)
        self.assertEqual(result['metrics']['blocked'], 1)
        self.assertEqual(result['events'][-1]['value'], None)

    def test_case_2067(self):
        operations = [
            dict(tx='a', action='begin'),
            dict(tx='a', action='write', key='k30', value=2067),
            dict(tx='b', action='begin'),
            dict(tx='b', action='read', key='k30'),
            dict(tx='a', action='commit'),
            dict(tx='b', action='read', key='k30'),
        ]
        result = simulate(operations)
        self.assertEqual(result['metrics']['blocked'], 1)
        self.assertEqual(result['events'][-1]['value'], 2067)

    def test_case_2068(self):
        operations = [
            dict(tx='a', action='begin'),
            dict(tx='a', action='write', key='k31', value=2068),
            dict(tx='b', action='begin'),
            dict(tx='b', action='read', key='k31'),
            dict(tx='a', action='rollback'),
            dict(tx='b', action='read', key='k31'),
        ]
        result = simulate(operations)
        self.assertEqual(result['metrics']['blocked'], 1)
        self.assertEqual(result['events'][-1]['value'], None)

    def test_case_2069(self):
        operations = [
            dict(tx='a', action='begin'),
            dict(tx='a', action='write', key='k32', value=2069),
            dict(tx='b', action='begin'),
            dict(tx='b', action='read', key='k32'),
            dict(tx='a', action='commit'),
            dict(tx='b', action='read', key='k32'),
        ]
        result = simulate(operations)
        self.assertEqual(result['metrics']['blocked'], 1)
        self.assertEqual(result['events'][-1]['value'], 2069)

    def test_case_2070(self):
        operations = [
            dict(tx='a', action='begin'),
            dict(tx='a', action='write', key='k33', value=2070),
            dict(tx='b', action='begin'),
            dict(tx='b', action='read', key='k33'),
            dict(tx='a', action='rollback'),
            dict(tx='b', action='read', key='k33'),
        ]
        result = simulate(operations)
        self.assertEqual(result['metrics']['blocked'], 1)
        self.assertEqual(result['events'][-1]['value'], None)

    def test_case_2071(self):
        operations = [
            dict(tx='a', action='begin'),
            dict(tx='a', action='write', key='k34', value=2071),
            dict(tx='b', action='begin'),
            dict(tx='b', action='read', key='k34'),
            dict(tx='a', action='commit'),
            dict(tx='b', action='read', key='k34'),
        ]
        result = simulate(operations)
        self.assertEqual(result['metrics']['blocked'], 1)
        self.assertEqual(result['events'][-1]['value'], 2071)

    def test_case_2072(self):
        operations = [
            dict(tx='a', action='begin'),
            dict(tx='a', action='write', key='k35', value=2072),
            dict(tx='b', action='begin'),
            dict(tx='b', action='read', key='k35'),
            dict(tx='a', action='rollback'),
            dict(tx='b', action='read', key='k35'),
        ]
        result = simulate(operations)
        self.assertEqual(result['metrics']['blocked'], 1)
        self.assertEqual(result['events'][-1]['value'], None)

    def test_case_2073(self):
        operations = [
            dict(tx='a', action='begin'),
            dict(tx='a', action='write', key='k36', value=2073),
            dict(tx='b', action='begin'),
            dict(tx='b', action='read', key='k36'),
            dict(tx='a', action='commit'),
            dict(tx='b', action='read', key='k36'),
        ]
        result = simulate(operations)
        self.assertEqual(result['metrics']['blocked'], 1)
        self.assertEqual(result['events'][-1]['value'], 2073)

    def test_case_2074(self):
        operations = [
            dict(tx='a', action='begin'),
            dict(tx='a', action='write', key='k37', value=2074),
            dict(tx='b', action='begin'),
            dict(tx='b', action='read', key='k37'),
            dict(tx='a', action='rollback'),
            dict(tx='b', action='read', key='k37'),
        ]
        result = simulate(operations)
        self.assertEqual(result['metrics']['blocked'], 1)
        self.assertEqual(result['events'][-1]['value'], None)

    def test_case_2075(self):
        operations = [
            dict(tx='a', action='begin'),
            dict(tx='a', action='write', key='k38', value=2075),
            dict(tx='b', action='begin'),
            dict(tx='b', action='read', key='k38'),
            dict(tx='a', action='commit'),
            dict(tx='b', action='read', key='k38'),
        ]
        result = simulate(operations)
        self.assertEqual(result['metrics']['blocked'], 1)
        self.assertEqual(result['events'][-1]['value'], 2075)

    def test_case_2076(self):
        operations = [
            dict(tx='a', action='begin'),
            dict(tx='a', action='write', key='k39', value=2076),
            dict(tx='b', action='begin'),
            dict(tx='b', action='read', key='k39'),
            dict(tx='a', action='rollback'),
            dict(tx='b', action='read', key='k39'),
        ]
        result = simulate(operations)
        self.assertEqual(result['metrics']['blocked'], 1)
        self.assertEqual(result['events'][-1]['value'], None)

    def test_case_2077(self):
        operations = [
            dict(tx='a', action='begin'),
            dict(tx='a', action='write', key='k40', value=2077),
            dict(tx='b', action='begin'),
            dict(tx='b', action='read', key='k40'),
            dict(tx='a', action='commit'),
            dict(tx='b', action='read', key='k40'),
        ]
        result = simulate(operations)
        self.assertEqual(result['metrics']['blocked'], 1)
        self.assertEqual(result['events'][-1]['value'], 2077)

    def test_case_2078(self):
        operations = [
            dict(tx='a', action='begin'),
            dict(tx='a', action='write', key='k41', value=2078),
            dict(tx='b', action='begin'),
            dict(tx='b', action='read', key='k41'),
            dict(tx='a', action='rollback'),
            dict(tx='b', action='read', key='k41'),
        ]
        result = simulate(operations)
        self.assertEqual(result['metrics']['blocked'], 1)
        self.assertEqual(result['events'][-1]['value'], None)

    def test_case_2079(self):
        operations = [
            dict(tx='a', action='begin'),
            dict(tx='a', action='write', key='k42', value=2079),
            dict(tx='b', action='begin'),
            dict(tx='b', action='read', key='k42'),
            dict(tx='a', action='commit'),
            dict(tx='b', action='read', key='k42'),
        ]
        result = simulate(operations)
        self.assertEqual(result['metrics']['blocked'], 1)
        self.assertEqual(result['events'][-1]['value'], 2079)

    def test_case_2080(self):
        operations = [
            dict(tx='a', action='begin'),
            dict(tx='a', action='write', key='k43', value=2080),
            dict(tx='b', action='begin'),
            dict(tx='b', action='read', key='k43'),
            dict(tx='a', action='rollback'),
            dict(tx='b', action='read', key='k43'),
        ]
        result = simulate(operations)
        self.assertEqual(result['metrics']['blocked'], 1)
        self.assertEqual(result['events'][-1]['value'], None)

    def test_case_2081(self):
        operations = [
            dict(tx='a', action='begin'),
            dict(tx='a', action='write', key='k44', value=2081),
            dict(tx='b', action='begin'),
            dict(tx='b', action='read', key='k44'),
            dict(tx='a', action='commit'),
            dict(tx='b', action='read', key='k44'),
        ]
        result = simulate(operations)
        self.assertEqual(result['metrics']['blocked'], 1)
        self.assertEqual(result['events'][-1]['value'], 2081)

    def test_case_2082(self):
        operations = [
            dict(tx='a', action='begin'),
            dict(tx='a', action='write', key='k45', value=2082),
            dict(tx='b', action='begin'),
            dict(tx='b', action='read', key='k45'),
            dict(tx='a', action='rollback'),
            dict(tx='b', action='read', key='k45'),
        ]
        result = simulate(operations)
        self.assertEqual(result['metrics']['blocked'], 1)
        self.assertEqual(result['events'][-1]['value'], None)

    def test_case_2083(self):
        operations = [
            dict(tx='a', action='begin'),
            dict(tx='a', action='write', key='k46', value=2083),
            dict(tx='b', action='begin'),
            dict(tx='b', action='read', key='k46'),
            dict(tx='a', action='commit'),
            dict(tx='b', action='read', key='k46'),
        ]
        result = simulate(operations)
        self.assertEqual(result['metrics']['blocked'], 1)
        self.assertEqual(result['events'][-1]['value'], 2083)

    def test_case_2084(self):
        operations = [
            dict(tx='a', action='begin'),
            dict(tx='a', action='write', key='k47', value=2084),
            dict(tx='b', action='begin'),
            dict(tx='b', action='read', key='k47'),
            dict(tx='a', action='rollback'),
            dict(tx='b', action='read', key='k47'),
        ]
        result = simulate(operations)
        self.assertEqual(result['metrics']['blocked'], 1)
        self.assertEqual(result['events'][-1]['value'], None)

    def test_case_2085(self):
        operations = [
            dict(tx='a', action='begin'),
            dict(tx='a', action='write', key='k48', value=2085),
            dict(tx='b', action='begin'),
            dict(tx='b', action='read', key='k48'),
            dict(tx='a', action='commit'),
            dict(tx='b', action='read', key='k48'),
        ]
        result = simulate(operations)
        self.assertEqual(result['metrics']['blocked'], 1)
        self.assertEqual(result['events'][-1]['value'], 2085)

    def test_case_2086(self):
        operations = [
            dict(tx='a', action='begin'),
            dict(tx='a', action='write', key='k49', value=2086),
            dict(tx='b', action='begin'),
            dict(tx='b', action='read', key='k49'),
            dict(tx='a', action='rollback'),
            dict(tx='b', action='read', key='k49'),
        ]
        result = simulate(operations)
        self.assertEqual(result['metrics']['blocked'], 1)
        self.assertEqual(result['events'][-1]['value'], None)

    def test_case_2087(self):
        operations = [
            dict(tx='a', action='begin'),
            dict(tx='a', action='write', key='k50', value=2087),
            dict(tx='b', action='begin'),
            dict(tx='b', action='read', key='k50'),
            dict(tx='a', action='commit'),
            dict(tx='b', action='read', key='k50'),
        ]
        result = simulate(operations)
        self.assertEqual(result['metrics']['blocked'], 1)
        self.assertEqual(result['events'][-1]['value'], 2087)

    def test_case_2088(self):
        operations = [
            dict(tx='a', action='begin'),
            dict(tx='a', action='write', key='k51', value=2088),
            dict(tx='b', action='begin'),
            dict(tx='b', action='read', key='k51'),
            dict(tx='a', action='rollback'),
            dict(tx='b', action='read', key='k51'),
        ]
        result = simulate(operations)
        self.assertEqual(result['metrics']['blocked'], 1)
        self.assertEqual(result['events'][-1]['value'], None)

    def test_case_2089(self):
        operations = [
            dict(tx='a', action='begin'),
            dict(tx='a', action='write', key='k52', value=2089),
            dict(tx='b', action='begin'),
            dict(tx='b', action='read', key='k52'),
            dict(tx='a', action='commit'),
            dict(tx='b', action='read', key='k52'),
        ]
        result = simulate(operations)
        self.assertEqual(result['metrics']['blocked'], 1)
        self.assertEqual(result['events'][-1]['value'], 2089)

    def test_case_2090(self):
        operations = [
            dict(tx='a', action='begin'),
            dict(tx='a', action='write', key='k53', value=2090),
            dict(tx='b', action='begin'),
            dict(tx='b', action='read', key='k53'),
            dict(tx='a', action='rollback'),
            dict(tx='b', action='read', key='k53'),
        ]
        result = simulate(operations)
        self.assertEqual(result['metrics']['blocked'], 1)
        self.assertEqual(result['events'][-1]['value'], None)

    def test_case_2091(self):
        operations = [
            dict(tx='a', action='begin'),
            dict(tx='a', action='write', key='k54', value=2091),
            dict(tx='b', action='begin'),
            dict(tx='b', action='read', key='k54'),
            dict(tx='a', action='commit'),
            dict(tx='b', action='read', key='k54'),
        ]
        result = simulate(operations)
        self.assertEqual(result['metrics']['blocked'], 1)
        self.assertEqual(result['events'][-1]['value'], 2091)

    def test_case_2092(self):
        operations = [
            dict(tx='a', action='begin'),
            dict(tx='a', action='write', key='k55', value=2092),
            dict(tx='b', action='begin'),
            dict(tx='b', action='read', key='k55'),
            dict(tx='a', action='rollback'),
            dict(tx='b', action='read', key='k55'),
        ]
        result = simulate(operations)
        self.assertEqual(result['metrics']['blocked'], 1)
        self.assertEqual(result['events'][-1]['value'], None)

    def test_case_2093(self):
        operations = [
            dict(tx='a', action='begin'),
            dict(tx='a', action='write', key='k56', value=2093),
            dict(tx='b', action='begin'),
            dict(tx='b', action='read', key='k56'),
            dict(tx='a', action='commit'),
            dict(tx='b', action='read', key='k56'),
        ]
        result = simulate(operations)
        self.assertEqual(result['metrics']['blocked'], 1)
        self.assertEqual(result['events'][-1]['value'], 2093)

    def test_case_2094(self):
        operations = [
            dict(tx='a', action='begin'),
            dict(tx='a', action='write', key='k57', value=2094),
            dict(tx='b', action='begin'),
            dict(tx='b', action='read', key='k57'),
            dict(tx='a', action='rollback'),
            dict(tx='b', action='read', key='k57'),
        ]
        result = simulate(operations)
        self.assertEqual(result['metrics']['blocked'], 1)
        self.assertEqual(result['events'][-1]['value'], None)

    def test_case_2095(self):
        operations = [
            dict(tx='a', action='begin'),
            dict(tx='a', action='write', key='k58', value=2095),
            dict(tx='b', action='begin'),
            dict(tx='b', action='read', key='k58'),
            dict(tx='a', action='commit'),
            dict(tx='b', action='read', key='k58'),
        ]
        result = simulate(operations)
        self.assertEqual(result['metrics']['blocked'], 1)
        self.assertEqual(result['events'][-1]['value'], 2095)

    def test_case_2096(self):
        operations = [
            dict(tx='a', action='begin'),
            dict(tx='a', action='write', key='k59', value=2096),
            dict(tx='b', action='begin'),
            dict(tx='b', action='read', key='k59'),
            dict(tx='a', action='rollback'),
            dict(tx='b', action='read', key='k59'),
        ]
        result = simulate(operations)
        self.assertEqual(result['metrics']['blocked'], 1)
        self.assertEqual(result['events'][-1]['value'], None)

    def test_case_2097(self):
        operations = [
            dict(tx='a', action='begin'),
            dict(tx='a', action='write', key='k60', value=2097),
            dict(tx='b', action='begin'),
            dict(tx='b', action='read', key='k60'),
            dict(tx='a', action='commit'),
            dict(tx='b', action='read', key='k60'),
        ]
        result = simulate(operations)
        self.assertEqual(result['metrics']['blocked'], 1)
        self.assertEqual(result['events'][-1]['value'], 2097)

    def test_case_2098(self):
        operations = [
            dict(tx='a', action='begin'),
            dict(tx='a', action='write', key='k61', value=2098),
            dict(tx='b', action='begin'),
            dict(tx='b', action='read', key='k61'),
            dict(tx='a', action='rollback'),
            dict(tx='b', action='read', key='k61'),
        ]
        result = simulate(operations)
        self.assertEqual(result['metrics']['blocked'], 1)
        self.assertEqual(result['events'][-1]['value'], None)

    def test_case_2099(self):
        operations = [
            dict(tx='a', action='begin'),
            dict(tx='a', action='write', key='k62', value=2099),
            dict(tx='b', action='begin'),
            dict(tx='b', action='read', key='k62'),
            dict(tx='a', action='commit'),
            dict(tx='b', action='read', key='k62'),
        ]
        result = simulate(operations)
        self.assertEqual(result['metrics']['blocked'], 1)
        self.assertEqual(result['events'][-1]['value'], 2099)

    def test_case_2100(self):
        operations = [
            dict(tx='a', action='begin'),
            dict(tx='a', action='write', key='k63', value=2100),
            dict(tx='b', action='begin'),
            dict(tx='b', action='read', key='k63'),
            dict(tx='a', action='rollback'),
            dict(tx='b', action='read', key='k63'),
        ]
        result = simulate(operations)
        self.assertEqual(result['metrics']['blocked'], 1)
        self.assertEqual(result['events'][-1]['value'], None)

    def test_case_2101(self):
        operations = [
            dict(tx='a', action='begin'),
            dict(tx='a', action='write', key='k64', value=2101),
            dict(tx='b', action='begin'),
            dict(tx='b', action='read', key='k64'),
            dict(tx='a', action='commit'),
            dict(tx='b', action='read', key='k64'),
        ]
        result = simulate(operations)
        self.assertEqual(result['metrics']['blocked'], 1)
        self.assertEqual(result['events'][-1]['value'], 2101)

    def test_case_2102(self):
        operations = [
            dict(tx='a', action='begin'),
            dict(tx='a', action='write', key='k65', value=2102),
            dict(tx='b', action='begin'),
            dict(tx='b', action='read', key='k65'),
            dict(tx='a', action='rollback'),
            dict(tx='b', action='read', key='k65'),
        ]
        result = simulate(operations)
        self.assertEqual(result['metrics']['blocked'], 1)
        self.assertEqual(result['events'][-1]['value'], None)

    def test_case_2103(self):
        operations = [
            dict(tx='a', action='begin'),
            dict(tx='a', action='write', key='k66', value=2103),
            dict(tx='b', action='begin'),
            dict(tx='b', action='read', key='k66'),
            dict(tx='a', action='commit'),
            dict(tx='b', action='read', key='k66'),
        ]
        result = simulate(operations)
        self.assertEqual(result['metrics']['blocked'], 1)
        self.assertEqual(result['events'][-1]['value'], 2103)

    def test_case_2104(self):
        operations = [
            dict(tx='a', action='begin'),
            dict(tx='a', action='write', key='k67', value=2104),
            dict(tx='b', action='begin'),
            dict(tx='b', action='read', key='k67'),
            dict(tx='a', action='rollback'),
            dict(tx='b', action='read', key='k67'),
        ]
        result = simulate(operations)
        self.assertEqual(result['metrics']['blocked'], 1)
        self.assertEqual(result['events'][-1]['value'], None)

    def test_case_2105(self):
        operations = [
            dict(tx='a', action='begin'),
            dict(tx='a', action='write', key='k68', value=2105),
            dict(tx='b', action='begin'),
            dict(tx='b', action='read', key='k68'),
            dict(tx='a', action='commit'),
            dict(tx='b', action='read', key='k68'),
        ]
        result = simulate(operations)
        self.assertEqual(result['metrics']['blocked'], 1)
        self.assertEqual(result['events'][-1]['value'], 2105)

    def test_case_2106(self):
        operations = [
            dict(tx='a', action='begin'),
            dict(tx='a', action='write', key='k69', value=2106),
            dict(tx='b', action='begin'),
            dict(tx='b', action='read', key='k69'),
            dict(tx='a', action='rollback'),
            dict(tx='b', action='read', key='k69'),
        ]
        result = simulate(operations)
        self.assertEqual(result['metrics']['blocked'], 1)
        self.assertEqual(result['events'][-1]['value'], None)

    def test_case_2107(self):
        operations = [
            dict(tx='a', action='begin'),
            dict(tx='a', action='write', key='k70', value=2107),
            dict(tx='b', action='begin'),
            dict(tx='b', action='read', key='k70'),
            dict(tx='a', action='commit'),
            dict(tx='b', action='read', key='k70'),
        ]
        result = simulate(operations)
        self.assertEqual(result['metrics']['blocked'], 1)
        self.assertEqual(result['events'][-1]['value'], 2107)

    def test_case_2108(self):
        operations = [
            dict(tx='a', action='begin'),
            dict(tx='a', action='write', key='k71', value=2108),
            dict(tx='b', action='begin'),
            dict(tx='b', action='read', key='k71'),
            dict(tx='a', action='rollback'),
            dict(tx='b', action='read', key='k71'),
        ]
        result = simulate(operations)
        self.assertEqual(result['metrics']['blocked'], 1)
        self.assertEqual(result['events'][-1]['value'], None)

    def test_case_2109(self):
        operations = [
            dict(tx='a', action='begin'),
            dict(tx='a', action='write', key='k72', value=2109),
            dict(tx='b', action='begin'),
            dict(tx='b', action='read', key='k72'),
            dict(tx='a', action='commit'),
            dict(tx='b', action='read', key='k72'),
        ]
        result = simulate(operations)
        self.assertEqual(result['metrics']['blocked'], 1)
        self.assertEqual(result['events'][-1]['value'], 2109)

    def test_case_2110(self):
        operations = [
            dict(tx='a', action='begin'),
            dict(tx='a', action='write', key='k73', value=2110),
            dict(tx='b', action='begin'),
            dict(tx='b', action='read', key='k73'),
            dict(tx='a', action='rollback'),
            dict(tx='b', action='read', key='k73'),
        ]
        result = simulate(operations)
        self.assertEqual(result['metrics']['blocked'], 1)
        self.assertEqual(result['events'][-1]['value'], None)

    def test_case_2111(self):
        operations = [
            dict(tx='a', action='begin'),
            dict(tx='a', action='write', key='k74', value=2111),
            dict(tx='b', action='begin'),
            dict(tx='b', action='read', key='k74'),
            dict(tx='a', action='commit'),
            dict(tx='b', action='read', key='k74'),
        ]
        result = simulate(operations)
        self.assertEqual(result['metrics']['blocked'], 1)
        self.assertEqual(result['events'][-1]['value'], 2111)

    def test_case_2112(self):
        operations = [
            dict(tx='a', action='begin'),
            dict(tx='a', action='write', key='k75', value=2112),
            dict(tx='b', action='begin'),
            dict(tx='b', action='read', key='k75'),
            dict(tx='a', action='rollback'),
            dict(tx='b', action='read', key='k75'),
        ]
        result = simulate(operations)
        self.assertEqual(result['metrics']['blocked'], 1)
        self.assertEqual(result['events'][-1]['value'], None)

    def test_case_2113(self):
        operations = [
            dict(tx='a', action='begin'),
            dict(tx='a', action='write', key='k76', value=2113),
            dict(tx='b', action='begin'),
            dict(tx='b', action='read', key='k76'),
            dict(tx='a', action='commit'),
            dict(tx='b', action='read', key='k76'),
        ]
        result = simulate(operations)
        self.assertEqual(result['metrics']['blocked'], 1)
        self.assertEqual(result['events'][-1]['value'], 2113)

    def test_case_2114(self):
        operations = [
            dict(tx='a', action='begin'),
            dict(tx='a', action='write', key='k77', value=2114),
            dict(tx='b', action='begin'),
            dict(tx='b', action='read', key='k77'),
            dict(tx='a', action='rollback'),
            dict(tx='b', action='read', key='k77'),
        ]
        result = simulate(operations)
        self.assertEqual(result['metrics']['blocked'], 1)
        self.assertEqual(result['events'][-1]['value'], None)

    def test_case_2115(self):
        operations = [
            dict(tx='a', action='begin'),
            dict(tx='a', action='write', key='k78', value=2115),
            dict(tx='b', action='begin'),
            dict(tx='b', action='read', key='k78'),
            dict(tx='a', action='commit'),
            dict(tx='b', action='read', key='k78'),
        ]
        result = simulate(operations)
        self.assertEqual(result['metrics']['blocked'], 1)
        self.assertEqual(result['events'][-1]['value'], 2115)

    def test_case_2116(self):
        operations = [
            dict(tx='a', action='begin'),
            dict(tx='a', action='write', key='k79', value=2116),
            dict(tx='b', action='begin'),
            dict(tx='b', action='read', key='k79'),
            dict(tx='a', action='rollback'),
            dict(tx='b', action='read', key='k79'),
        ]
        result = simulate(operations)
        self.assertEqual(result['metrics']['blocked'], 1)
        self.assertEqual(result['events'][-1]['value'], None)

    def test_case_2117(self):
        operations = [
            dict(tx='a', action='begin'),
            dict(tx='a', action='write', key='k80', value=2117),
            dict(tx='b', action='begin'),
            dict(tx='b', action='read', key='k80'),
            dict(tx='a', action='commit'),
            dict(tx='b', action='read', key='k80'),
        ]
        result = simulate(operations)
        self.assertEqual(result['metrics']['blocked'], 1)
        self.assertEqual(result['events'][-1]['value'], 2117)

    def test_case_2118(self):
        operations = [
            dict(tx='a', action='begin'),
            dict(tx='a', action='write', key='k81', value=2118),
            dict(tx='b', action='begin'),
            dict(tx='b', action='read', key='k81'),
            dict(tx='a', action='rollback'),
            dict(tx='b', action='read', key='k81'),
        ]
        result = simulate(operations)
        self.assertEqual(result['metrics']['blocked'], 1)
        self.assertEqual(result['events'][-1]['value'], None)

    def test_case_2119(self):
        operations = [
            dict(tx='a', action='begin'),
            dict(tx='a', action='write', key='k82', value=2119),
            dict(tx='b', action='begin'),
            dict(tx='b', action='read', key='k82'),
            dict(tx='a', action='commit'),
            dict(tx='b', action='read', key='k82'),
        ]
        result = simulate(operations)
        self.assertEqual(result['metrics']['blocked'], 1)
        self.assertEqual(result['events'][-1]['value'], 2119)

    def test_case_2120(self):
        operations = [
            dict(tx='a', action='begin'),
            dict(tx='a', action='write', key='k83', value=2120),
            dict(tx='b', action='begin'),
            dict(tx='b', action='read', key='k83'),
            dict(tx='a', action='rollback'),
            dict(tx='b', action='read', key='k83'),
        ]
        result = simulate(operations)
        self.assertEqual(result['metrics']['blocked'], 1)
        self.assertEqual(result['events'][-1]['value'], None)

    def test_case_2121(self):
        operations = [
            dict(tx='a', action='begin'),
            dict(tx='a', action='write', key='k84', value=2121),
            dict(tx='b', action='begin'),
            dict(tx='b', action='read', key='k84'),
            dict(tx='a', action='commit'),
            dict(tx='b', action='read', key='k84'),
        ]
        result = simulate(operations)
        self.assertEqual(result['metrics']['blocked'], 1)
        self.assertEqual(result['events'][-1]['value'], 2121)

    def test_case_2122(self):
        operations = [
            dict(tx='a', action='begin'),
            dict(tx='a', action='write', key='k85', value=2122),
            dict(tx='b', action='begin'),
            dict(tx='b', action='read', key='k85'),
            dict(tx='a', action='rollback'),
            dict(tx='b', action='read', key='k85'),
        ]
        result = simulate(operations)
        self.assertEqual(result['metrics']['blocked'], 1)
        self.assertEqual(result['events'][-1]['value'], None)

    def test_case_2123(self):
        operations = [
            dict(tx='a', action='begin'),
            dict(tx='a', action='write', key='k86', value=2123),
            dict(tx='b', action='begin'),
            dict(tx='b', action='read', key='k86'),
            dict(tx='a', action='commit'),
            dict(tx='b', action='read', key='k86'),
        ]
        result = simulate(operations)
        self.assertEqual(result['metrics']['blocked'], 1)
        self.assertEqual(result['events'][-1]['value'], 2123)

    def test_case_2124(self):
        operations = [
            dict(tx='a', action='begin'),
            dict(tx='a', action='write', key='k87', value=2124),
            dict(tx='b', action='begin'),
            dict(tx='b', action='read', key='k87'),
            dict(tx='a', action='rollback'),
            dict(tx='b', action='read', key='k87'),
        ]
        result = simulate(operations)
        self.assertEqual(result['metrics']['blocked'], 1)
        self.assertEqual(result['events'][-1]['value'], None)

    def test_case_2125(self):
        operations = [
            dict(tx='a', action='begin'),
            dict(tx='a', action='write', key='k88', value=2125),
            dict(tx='b', action='begin'),
            dict(tx='b', action='read', key='k88'),
            dict(tx='a', action='commit'),
            dict(tx='b', action='read', key='k88'),
        ]
        result = simulate(operations)
        self.assertEqual(result['metrics']['blocked'], 1)
        self.assertEqual(result['events'][-1]['value'], 2125)

    def test_case_2126(self):
        operations = [
            dict(tx='a', action='begin'),
            dict(tx='a', action='write', key='k89', value=2126),
            dict(tx='b', action='begin'),
            dict(tx='b', action='read', key='k89'),
            dict(tx='a', action='rollback'),
            dict(tx='b', action='read', key='k89'),
        ]
        result = simulate(operations)
        self.assertEqual(result['metrics']['blocked'], 1)
        self.assertEqual(result['events'][-1]['value'], None)

    def test_case_2127(self):
        operations = [
            dict(tx='a', action='begin'),
            dict(tx='a', action='write', key='k90', value=2127),
            dict(tx='b', action='begin'),
            dict(tx='b', action='read', key='k90'),
            dict(tx='a', action='commit'),
            dict(tx='b', action='read', key='k90'),
        ]
        result = simulate(operations)
        self.assertEqual(result['metrics']['blocked'], 1)
        self.assertEqual(result['events'][-1]['value'], 2127)

    def test_case_2128(self):
        operations = [
            dict(tx='a', action='begin'),
            dict(tx='a', action='write', key='k91', value=2128),
            dict(tx='b', action='begin'),
            dict(tx='b', action='read', key='k91'),
            dict(tx='a', action='rollback'),
            dict(tx='b', action='read', key='k91'),
        ]
        result = simulate(operations)
        self.assertEqual(result['metrics']['blocked'], 1)
        self.assertEqual(result['events'][-1]['value'], None)

    def test_case_2129(self):
        operations = [
            dict(tx='a', action='begin'),
            dict(tx='a', action='write', key='k92', value=2129),
            dict(tx='b', action='begin'),
            dict(tx='b', action='read', key='k92'),
            dict(tx='a', action='commit'),
            dict(tx='b', action='read', key='k92'),
        ]
        result = simulate(operations)
        self.assertEqual(result['metrics']['blocked'], 1)
        self.assertEqual(result['events'][-1]['value'], 2129)

    def test_case_2130(self):
        operations = [
            dict(tx='a', action='begin'),
            dict(tx='a', action='write', key='k93', value=2130),
            dict(tx='b', action='begin'),
            dict(tx='b', action='read', key='k93'),
            dict(tx='a', action='rollback'),
            dict(tx='b', action='read', key='k93'),
        ]
        result = simulate(operations)
        self.assertEqual(result['metrics']['blocked'], 1)
        self.assertEqual(result['events'][-1]['value'], None)

    def test_case_2131(self):
        operations = [
            dict(tx='a', action='begin'),
            dict(tx='a', action='write', key='k94', value=2131),
            dict(tx='b', action='begin'),
            dict(tx='b', action='read', key='k94'),
            dict(tx='a', action='commit'),
            dict(tx='b', action='read', key='k94'),
        ]
        result = simulate(operations)
        self.assertEqual(result['metrics']['blocked'], 1)
        self.assertEqual(result['events'][-1]['value'], 2131)

    def test_case_2132(self):
        operations = [
            dict(tx='a', action='begin'),
            dict(tx='a', action='write', key='k95', value=2132),
            dict(tx='b', action='begin'),
            dict(tx='b', action='read', key='k95'),
            dict(tx='a', action='rollback'),
            dict(tx='b', action='read', key='k95'),
        ]
        result = simulate(operations)
        self.assertEqual(result['metrics']['blocked'], 1)
        self.assertEqual(result['events'][-1]['value'], None)

    def test_case_2133(self):
        operations = [
            dict(tx='a', action='begin'),
            dict(tx='a', action='write', key='k96', value=2133),
            dict(tx='b', action='begin'),
            dict(tx='b', action='read', key='k96'),
            dict(tx='a', action='commit'),
            dict(tx='b', action='read', key='k96'),
        ]
        result = simulate(operations)
        self.assertEqual(result['metrics']['blocked'], 1)
        self.assertEqual(result['events'][-1]['value'], 2133)

    def test_case_2134(self):
        operations = [
            dict(tx='a', action='begin'),
            dict(tx='a', action='write', key='k0', value=2134),
            dict(tx='b', action='begin'),
            dict(tx='b', action='read', key='k0'),
            dict(tx='a', action='rollback'),
            dict(tx='b', action='read', key='k0'),
        ]
        result = simulate(operations)
        self.assertEqual(result['metrics']['blocked'], 1)
        self.assertEqual(result['events'][-1]['value'], None)

    def test_case_2135(self):
        operations = [
            dict(tx='a', action='begin'),
            dict(tx='a', action='write', key='k1', value=2135),
            dict(tx='b', action='begin'),
            dict(tx='b', action='read', key='k1'),
            dict(tx='a', action='commit'),
            dict(tx='b', action='read', key='k1'),
        ]
        result = simulate(operations)
        self.assertEqual(result['metrics']['blocked'], 1)
        self.assertEqual(result['events'][-1]['value'], 2135)

    def test_case_2136(self):
        operations = [
            dict(tx='a', action='begin'),
            dict(tx='a', action='write', key='k2', value=2136),
            dict(tx='b', action='begin'),
            dict(tx='b', action='read', key='k2'),
            dict(tx='a', action='rollback'),
            dict(tx='b', action='read', key='k2'),
        ]
        result = simulate(operations)
        self.assertEqual(result['metrics']['blocked'], 1)
        self.assertEqual(result['events'][-1]['value'], None)

    def test_case_2137(self):
        operations = [
            dict(tx='a', action='begin'),
            dict(tx='a', action='write', key='k3', value=2137),
            dict(tx='b', action='begin'),
            dict(tx='b', action='read', key='k3'),
            dict(tx='a', action='commit'),
            dict(tx='b', action='read', key='k3'),
        ]
        result = simulate(operations)
        self.assertEqual(result['metrics']['blocked'], 1)
        self.assertEqual(result['events'][-1]['value'], 2137)

    def test_case_2138(self):
        operations = [
            dict(tx='a', action='begin'),
            dict(tx='a', action='write', key='k4', value=2138),
            dict(tx='b', action='begin'),
            dict(tx='b', action='read', key='k4'),
            dict(tx='a', action='rollback'),
            dict(tx='b', action='read', key='k4'),
        ]
        result = simulate(operations)
        self.assertEqual(result['metrics']['blocked'], 1)
        self.assertEqual(result['events'][-1]['value'], None)

    def test_case_2139(self):
        operations = [
            dict(tx='a', action='begin'),
            dict(tx='a', action='write', key='k5', value=2139),
            dict(tx='b', action='begin'),
            dict(tx='b', action='read', key='k5'),
            dict(tx='a', action='commit'),
            dict(tx='b', action='read', key='k5'),
        ]
        result = simulate(operations)
        self.assertEqual(result['metrics']['blocked'], 1)
        self.assertEqual(result['events'][-1]['value'], 2139)

    def test_case_2140(self):
        operations = [
            dict(tx='a', action='begin'),
            dict(tx='a', action='write', key='k6', value=2140),
            dict(tx='b', action='begin'),
            dict(tx='b', action='read', key='k6'),
            dict(tx='a', action='rollback'),
            dict(tx='b', action='read', key='k6'),
        ]
        result = simulate(operations)
        self.assertEqual(result['metrics']['blocked'], 1)
        self.assertEqual(result['events'][-1]['value'], None)

    def test_case_2141(self):
        operations = [
            dict(tx='a', action='begin'),
            dict(tx='a', action='write', key='k7', value=2141),
            dict(tx='b', action='begin'),
            dict(tx='b', action='read', key='k7'),
            dict(tx='a', action='commit'),
            dict(tx='b', action='read', key='k7'),
        ]
        result = simulate(operations)
        self.assertEqual(result['metrics']['blocked'], 1)
        self.assertEqual(result['events'][-1]['value'], 2141)

    def test_case_2142(self):
        operations = [
            dict(tx='a', action='begin'),
            dict(tx='a', action='write', key='k8', value=2142),
            dict(tx='b', action='begin'),
            dict(tx='b', action='read', key='k8'),
            dict(tx='a', action='rollback'),
            dict(tx='b', action='read', key='k8'),
        ]
        result = simulate(operations)
        self.assertEqual(result['metrics']['blocked'], 1)
        self.assertEqual(result['events'][-1]['value'], None)

    def test_case_2143(self):
        operations = [
            dict(tx='a', action='begin'),
            dict(tx='a', action='write', key='k9', value=2143),
            dict(tx='b', action='begin'),
            dict(tx='b', action='read', key='k9'),
            dict(tx='a', action='commit'),
            dict(tx='b', action='read', key='k9'),
        ]
        result = simulate(operations)
        self.assertEqual(result['metrics']['blocked'], 1)
        self.assertEqual(result['events'][-1]['value'], 2143)

    def test_case_2144(self):
        operations = [
            dict(tx='a', action='begin'),
            dict(tx='a', action='write', key='k10', value=2144),
            dict(tx='b', action='begin'),
            dict(tx='b', action='read', key='k10'),
            dict(tx='a', action='rollback'),
            dict(tx='b', action='read', key='k10'),
        ]
        result = simulate(operations)
        self.assertEqual(result['metrics']['blocked'], 1)
        self.assertEqual(result['events'][-1]['value'], None)

    def test_case_2145(self):
        operations = [
            dict(tx='a', action='begin'),
            dict(tx='a', action='write', key='k11', value=2145),
            dict(tx='b', action='begin'),
            dict(tx='b', action='read', key='k11'),
            dict(tx='a', action='commit'),
            dict(tx='b', action='read', key='k11'),
        ]
        result = simulate(operations)
        self.assertEqual(result['metrics']['blocked'], 1)
        self.assertEqual(result['events'][-1]['value'], 2145)

    def test_case_2146(self):
        operations = [
            dict(tx='a', action='begin'),
            dict(tx='a', action='write', key='k12', value=2146),
            dict(tx='b', action='begin'),
            dict(tx='b', action='read', key='k12'),
            dict(tx='a', action='rollback'),
            dict(tx='b', action='read', key='k12'),
        ]
        result = simulate(operations)
        self.assertEqual(result['metrics']['blocked'], 1)
        self.assertEqual(result['events'][-1]['value'], None)

    def test_case_2147(self):
        operations = [
            dict(tx='a', action='begin'),
            dict(tx='a', action='write', key='k13', value=2147),
            dict(tx='b', action='begin'),
            dict(tx='b', action='read', key='k13'),
            dict(tx='a', action='commit'),
            dict(tx='b', action='read', key='k13'),
        ]
        result = simulate(operations)
        self.assertEqual(result['metrics']['blocked'], 1)
        self.assertEqual(result['events'][-1]['value'], 2147)

    def test_case_2148(self):
        operations = [
            dict(tx='a', action='begin'),
            dict(tx='a', action='write', key='k14', value=2148),
            dict(tx='b', action='begin'),
            dict(tx='b', action='read', key='k14'),
            dict(tx='a', action='rollback'),
            dict(tx='b', action='read', key='k14'),
        ]
        result = simulate(operations)
        self.assertEqual(result['metrics']['blocked'], 1)
        self.assertEqual(result['events'][-1]['value'], None)

    def test_case_2149(self):
        operations = [
            dict(tx='a', action='begin'),
            dict(tx='a', action='write', key='k15', value=2149),
            dict(tx='b', action='begin'),
            dict(tx='b', action='read', key='k15'),
            dict(tx='a', action='commit'),
            dict(tx='b', action='read', key='k15'),
        ]
        result = simulate(operations)
        self.assertEqual(result['metrics']['blocked'], 1)
        self.assertEqual(result['events'][-1]['value'], 2149)

    def test_case_2150(self):
        operations = [
            dict(tx='a', action='begin'),
            dict(tx='a', action='write', key='k16', value=2150),
            dict(tx='b', action='begin'),
            dict(tx='b', action='read', key='k16'),
            dict(tx='a', action='rollback'),
            dict(tx='b', action='read', key='k16'),
        ]
        result = simulate(operations)
        self.assertEqual(result['metrics']['blocked'], 1)
        self.assertEqual(result['events'][-1]['value'], None)

    def test_case_2151(self):
        operations = [
            dict(tx='a', action='begin'),
            dict(tx='a', action='write', key='k17', value=2151),
            dict(tx='b', action='begin'),
            dict(tx='b', action='read', key='k17'),
            dict(tx='a', action='commit'),
            dict(tx='b', action='read', key='k17'),
        ]
        result = simulate(operations)
        self.assertEqual(result['metrics']['blocked'], 1)
        self.assertEqual(result['events'][-1]['value'], 2151)

    def test_case_2152(self):
        operations = [
            dict(tx='a', action='begin'),
            dict(tx='a', action='write', key='k18', value=2152),
            dict(tx='b', action='begin'),
            dict(tx='b', action='read', key='k18'),
            dict(tx='a', action='rollback'),
            dict(tx='b', action='read', key='k18'),
        ]
        result = simulate(operations)
        self.assertEqual(result['metrics']['blocked'], 1)
        self.assertEqual(result['events'][-1]['value'], None)

    def test_case_2153(self):
        operations = [
            dict(tx='a', action='begin'),
            dict(tx='a', action='write', key='k19', value=2153),
            dict(tx='b', action='begin'),
            dict(tx='b', action='read', key='k19'),
            dict(tx='a', action='commit'),
            dict(tx='b', action='read', key='k19'),
        ]
        result = simulate(operations)
        self.assertEqual(result['metrics']['blocked'], 1)
        self.assertEqual(result['events'][-1]['value'], 2153)

    def test_case_2154(self):
        operations = [
            dict(tx='a', action='begin'),
            dict(tx='a', action='write', key='k20', value=2154),
            dict(tx='b', action='begin'),
            dict(tx='b', action='read', key='k20'),
            dict(tx='a', action='rollback'),
            dict(tx='b', action='read', key='k20'),
        ]
        result = simulate(operations)
        self.assertEqual(result['metrics']['blocked'], 1)
        self.assertEqual(result['events'][-1]['value'], None)

    def test_case_2155(self):
        operations = [
            dict(tx='a', action='begin'),
            dict(tx='a', action='write', key='k21', value=2155),
            dict(tx='b', action='begin'),
            dict(tx='b', action='read', key='k21'),
            dict(tx='a', action='commit'),
            dict(tx='b', action='read', key='k21'),
        ]
        result = simulate(operations)
        self.assertEqual(result['metrics']['blocked'], 1)
        self.assertEqual(result['events'][-1]['value'], 2155)

    def test_case_2156(self):
        operations = [
            dict(tx='a', action='begin'),
            dict(tx='a', action='write', key='k22', value=2156),
            dict(tx='b', action='begin'),
            dict(tx='b', action='read', key='k22'),
            dict(tx='a', action='rollback'),
            dict(tx='b', action='read', key='k22'),
        ]
        result = simulate(operations)
        self.assertEqual(result['metrics']['blocked'], 1)
        self.assertEqual(result['events'][-1]['value'], None)

    def test_case_2157(self):
        operations = [
            dict(tx='a', action='begin'),
            dict(tx='a', action='write', key='k23', value=2157),
            dict(tx='b', action='begin'),
            dict(tx='b', action='read', key='k23'),
            dict(tx='a', action='commit'),
            dict(tx='b', action='read', key='k23'),
        ]
        result = simulate(operations)
        self.assertEqual(result['metrics']['blocked'], 1)
        self.assertEqual(result['events'][-1]['value'], 2157)

    def test_case_2158(self):
        operations = [
            dict(tx='a', action='begin'),
            dict(tx='a', action='write', key='k24', value=2158),
            dict(tx='b', action='begin'),
            dict(tx='b', action='read', key='k24'),
            dict(tx='a', action='rollback'),
            dict(tx='b', action='read', key='k24'),
        ]
        result = simulate(operations)
        self.assertEqual(result['metrics']['blocked'], 1)
        self.assertEqual(result['events'][-1]['value'], None)

    def test_case_2159(self):
        operations = [
            dict(tx='a', action='begin'),
            dict(tx='a', action='write', key='k25', value=2159),
            dict(tx='b', action='begin'),
            dict(tx='b', action='read', key='k25'),
            dict(tx='a', action='commit'),
            dict(tx='b', action='read', key='k25'),
        ]
        result = simulate(operations)
        self.assertEqual(result['metrics']['blocked'], 1)
        self.assertEqual(result['events'][-1]['value'], 2159)

    def test_case_2160(self):
        operations = [
            dict(tx='a', action='begin'),
            dict(tx='a', action='write', key='k26', value=2160),
            dict(tx='b', action='begin'),
            dict(tx='b', action='read', key='k26'),
            dict(tx='a', action='rollback'),
            dict(tx='b', action='read', key='k26'),
        ]
        result = simulate(operations)
        self.assertEqual(result['metrics']['blocked'], 1)
        self.assertEqual(result['events'][-1]['value'], None)

    def test_case_2161(self):
        operations = [
            dict(tx='a', action='begin'),
            dict(tx='a', action='write', key='k27', value=2161),
            dict(tx='b', action='begin'),
            dict(tx='b', action='read', key='k27'),
            dict(tx='a', action='commit'),
            dict(tx='b', action='read', key='k27'),
        ]
        result = simulate(operations)
        self.assertEqual(result['metrics']['blocked'], 1)
        self.assertEqual(result['events'][-1]['value'], 2161)

    def test_case_2162(self):
        operations = [
            dict(tx='a', action='begin'),
            dict(tx='a', action='write', key='k28', value=2162),
            dict(tx='b', action='begin'),
            dict(tx='b', action='read', key='k28'),
            dict(tx='a', action='rollback'),
            dict(tx='b', action='read', key='k28'),
        ]
        result = simulate(operations)
        self.assertEqual(result['metrics']['blocked'], 1)
        self.assertEqual(result['events'][-1]['value'], None)

    def test_case_2163(self):
        operations = [
            dict(tx='a', action='begin'),
            dict(tx='a', action='write', key='k29', value=2163),
            dict(tx='b', action='begin'),
            dict(tx='b', action='read', key='k29'),
            dict(tx='a', action='commit'),
            dict(tx='b', action='read', key='k29'),
        ]
        result = simulate(operations)
        self.assertEqual(result['metrics']['blocked'], 1)
        self.assertEqual(result['events'][-1]['value'], 2163)

    def test_case_2164(self):
        operations = [
            dict(tx='a', action='begin'),
            dict(tx='a', action='write', key='k30', value=2164),
            dict(tx='b', action='begin'),
            dict(tx='b', action='read', key='k30'),
            dict(tx='a', action='rollback'),
            dict(tx='b', action='read', key='k30'),
        ]
        result = simulate(operations)
        self.assertEqual(result['metrics']['blocked'], 1)
        self.assertEqual(result['events'][-1]['value'], None)

    def test_case_2165(self):
        operations = [
            dict(tx='a', action='begin'),
            dict(tx='a', action='write', key='k31', value=2165),
            dict(tx='b', action='begin'),
            dict(tx='b', action='read', key='k31'),
            dict(tx='a', action='commit'),
            dict(tx='b', action='read', key='k31'),
        ]
        result = simulate(operations)
        self.assertEqual(result['metrics']['blocked'], 1)
        self.assertEqual(result['events'][-1]['value'], 2165)

    def test_case_2166(self):
        operations = [
            dict(tx='a', action='begin'),
            dict(tx='a', action='write', key='k32', value=2166),
            dict(tx='b', action='begin'),
            dict(tx='b', action='read', key='k32'),
            dict(tx='a', action='rollback'),
            dict(tx='b', action='read', key='k32'),
        ]
        result = simulate(operations)
        self.assertEqual(result['metrics']['blocked'], 1)
        self.assertEqual(result['events'][-1]['value'], None)

    def test_case_2167(self):
        operations = [
            dict(tx='a', action='begin'),
            dict(tx='a', action='write', key='k33', value=2167),
            dict(tx='b', action='begin'),
            dict(tx='b', action='read', key='k33'),
            dict(tx='a', action='commit'),
            dict(tx='b', action='read', key='k33'),
        ]
        result = simulate(operations)
        self.assertEqual(result['metrics']['blocked'], 1)
        self.assertEqual(result['events'][-1]['value'], 2167)

    def test_case_2168(self):
        operations = [
            dict(tx='a', action='begin'),
            dict(tx='a', action='write', key='k34', value=2168),
            dict(tx='b', action='begin'),
            dict(tx='b', action='read', key='k34'),
            dict(tx='a', action='rollback'),
            dict(tx='b', action='read', key='k34'),
        ]
        result = simulate(operations)
        self.assertEqual(result['metrics']['blocked'], 1)
        self.assertEqual(result['events'][-1]['value'], None)

    def test_case_2169(self):
        operations = [
            dict(tx='a', action='begin'),
            dict(tx='a', action='write', key='k35', value=2169),
            dict(tx='b', action='begin'),
            dict(tx='b', action='read', key='k35'),
            dict(tx='a', action='commit'),
            dict(tx='b', action='read', key='k35'),
        ]
        result = simulate(operations)
        self.assertEqual(result['metrics']['blocked'], 1)
        self.assertEqual(result['events'][-1]['value'], 2169)

    def test_case_2170(self):
        operations = [
            dict(tx='a', action='begin'),
            dict(tx='a', action='write', key='k36', value=2170),
            dict(tx='b', action='begin'),
            dict(tx='b', action='read', key='k36'),
            dict(tx='a', action='rollback'),
            dict(tx='b', action='read', key='k36'),
        ]
        result = simulate(operations)
        self.assertEqual(result['metrics']['blocked'], 1)
        self.assertEqual(result['events'][-1]['value'], None)

    def test_case_2171(self):
        operations = [
            dict(tx='a', action='begin'),
            dict(tx='a', action='write', key='k37', value=2171),
            dict(tx='b', action='begin'),
            dict(tx='b', action='read', key='k37'),
            dict(tx='a', action='commit'),
            dict(tx='b', action='read', key='k37'),
        ]
        result = simulate(operations)
        self.assertEqual(result['metrics']['blocked'], 1)
        self.assertEqual(result['events'][-1]['value'], 2171)

    def test_case_2172(self):
        operations = [
            dict(tx='a', action='begin'),
            dict(tx='a', action='write', key='k38', value=2172),
            dict(tx='b', action='begin'),
            dict(tx='b', action='read', key='k38'),
            dict(tx='a', action='rollback'),
            dict(tx='b', action='read', key='k38'),
        ]
        result = simulate(operations)
        self.assertEqual(result['metrics']['blocked'], 1)
        self.assertEqual(result['events'][-1]['value'], None)

    def test_case_2173(self):
        operations = [
            dict(tx='a', action='begin'),
            dict(tx='a', action='write', key='k39', value=2173),
            dict(tx='b', action='begin'),
            dict(tx='b', action='read', key='k39'),
            dict(tx='a', action='commit'),
            dict(tx='b', action='read', key='k39'),
        ]
        result = simulate(operations)
        self.assertEqual(result['metrics']['blocked'], 1)
        self.assertEqual(result['events'][-1]['value'], 2173)

    def test_case_2174(self):
        operations = [
            dict(tx='a', action='begin'),
            dict(tx='a', action='write', key='k40', value=2174),
            dict(tx='b', action='begin'),
            dict(tx='b', action='read', key='k40'),
            dict(tx='a', action='rollback'),
            dict(tx='b', action='read', key='k40'),
        ]
        result = simulate(operations)
        self.assertEqual(result['metrics']['blocked'], 1)
        self.assertEqual(result['events'][-1]['value'], None)

    def test_case_2175(self):
        operations = [
            dict(tx='a', action='begin'),
            dict(tx='a', action='write', key='k41', value=2175),
            dict(tx='b', action='begin'),
            dict(tx='b', action='read', key='k41'),
            dict(tx='a', action='commit'),
            dict(tx='b', action='read', key='k41'),
        ]
        result = simulate(operations)
        self.assertEqual(result['metrics']['blocked'], 1)
        self.assertEqual(result['events'][-1]['value'], 2175)

    def test_case_2176(self):
        operations = [
            dict(tx='a', action='begin'),
            dict(tx='a', action='write', key='k42', value=2176),
            dict(tx='b', action='begin'),
            dict(tx='b', action='read', key='k42'),
            dict(tx='a', action='rollback'),
            dict(tx='b', action='read', key='k42'),
        ]
        result = simulate(operations)
        self.assertEqual(result['metrics']['blocked'], 1)
        self.assertEqual(result['events'][-1]['value'], None)

    def test_case_2177(self):
        operations = [
            dict(tx='a', action='begin'),
            dict(tx='a', action='write', key='k43', value=2177),
            dict(tx='b', action='begin'),
            dict(tx='b', action='read', key='k43'),
            dict(tx='a', action='commit'),
            dict(tx='b', action='read', key='k43'),
        ]
        result = simulate(operations)
        self.assertEqual(result['metrics']['blocked'], 1)
        self.assertEqual(result['events'][-1]['value'], 2177)

    def test_case_2178(self):
        operations = [
            dict(tx='a', action='begin'),
            dict(tx='a', action='write', key='k44', value=2178),
            dict(tx='b', action='begin'),
            dict(tx='b', action='read', key='k44'),
            dict(tx='a', action='rollback'),
            dict(tx='b', action='read', key='k44'),
        ]
        result = simulate(operations)
        self.assertEqual(result['metrics']['blocked'], 1)
        self.assertEqual(result['events'][-1]['value'], None)

    def test_case_2179(self):
        operations = [
            dict(tx='a', action='begin'),
            dict(tx='a', action='write', key='k45', value=2179),
            dict(tx='b', action='begin'),
            dict(tx='b', action='read', key='k45'),
            dict(tx='a', action='commit'),
            dict(tx='b', action='read', key='k45'),
        ]
        result = simulate(operations)
        self.assertEqual(result['metrics']['blocked'], 1)
        self.assertEqual(result['events'][-1]['value'], 2179)

    def test_case_2180(self):
        operations = [
            dict(tx='a', action='begin'),
            dict(tx='a', action='write', key='k46', value=2180),
            dict(tx='b', action='begin'),
            dict(tx='b', action='read', key='k46'),
            dict(tx='a', action='rollback'),
            dict(tx='b', action='read', key='k46'),
        ]
        result = simulate(operations)
        self.assertEqual(result['metrics']['blocked'], 1)
        self.assertEqual(result['events'][-1]['value'], None)

    def test_case_2181(self):
        operations = [
            dict(tx='a', action='begin'),
            dict(tx='a', action='write', key='k47', value=2181),
            dict(tx='b', action='begin'),
            dict(tx='b', action='read', key='k47'),
            dict(tx='a', action='commit'),
            dict(tx='b', action='read', key='k47'),
        ]
        result = simulate(operations)
        self.assertEqual(result['metrics']['blocked'], 1)
        self.assertEqual(result['events'][-1]['value'], 2181)

    def test_case_2182(self):
        operations = [
            dict(tx='a', action='begin'),
            dict(tx='a', action='write', key='k48', value=2182),
            dict(tx='b', action='begin'),
            dict(tx='b', action='read', key='k48'),
            dict(tx='a', action='rollback'),
            dict(tx='b', action='read', key='k48'),
        ]
        result = simulate(operations)
        self.assertEqual(result['metrics']['blocked'], 1)
        self.assertEqual(result['events'][-1]['value'], None)

    def test_case_2183(self):
        operations = [
            dict(tx='a', action='begin'),
            dict(tx='a', action='write', key='k49', value=2183),
            dict(tx='b', action='begin'),
            dict(tx='b', action='read', key='k49'),
            dict(tx='a', action='commit'),
            dict(tx='b', action='read', key='k49'),
        ]
        result = simulate(operations)
        self.assertEqual(result['metrics']['blocked'], 1)
        self.assertEqual(result['events'][-1]['value'], 2183)

    def test_case_2184(self):
        operations = [
            dict(tx='a', action='begin'),
            dict(tx='a', action='write', key='k50', value=2184),
            dict(tx='b', action='begin'),
            dict(tx='b', action='read', key='k50'),
            dict(tx='a', action='rollback'),
            dict(tx='b', action='read', key='k50'),
        ]
        result = simulate(operations)
        self.assertEqual(result['metrics']['blocked'], 1)
        self.assertEqual(result['events'][-1]['value'], None)

    def test_case_2185(self):
        operations = [
            dict(tx='a', action='begin'),
            dict(tx='a', action='write', key='k51', value=2185),
            dict(tx='b', action='begin'),
            dict(tx='b', action='read', key='k51'),
            dict(tx='a', action='commit'),
            dict(tx='b', action='read', key='k51'),
        ]
        result = simulate(operations)
        self.assertEqual(result['metrics']['blocked'], 1)
        self.assertEqual(result['events'][-1]['value'], 2185)

    def test_case_2186(self):
        operations = [
            dict(tx='a', action='begin'),
            dict(tx='a', action='write', key='k52', value=2186),
            dict(tx='b', action='begin'),
            dict(tx='b', action='read', key='k52'),
            dict(tx='a', action='rollback'),
            dict(tx='b', action='read', key='k52'),
        ]
        result = simulate(operations)
        self.assertEqual(result['metrics']['blocked'], 1)
        self.assertEqual(result['events'][-1]['value'], None)

    def test_case_2187(self):
        operations = [
            dict(tx='a', action='begin'),
            dict(tx='a', action='write', key='k53', value=2187),
            dict(tx='b', action='begin'),
            dict(tx='b', action='read', key='k53'),
            dict(tx='a', action='commit'),
            dict(tx='b', action='read', key='k53'),
        ]
        result = simulate(operations)
        self.assertEqual(result['metrics']['blocked'], 1)
        self.assertEqual(result['events'][-1]['value'], 2187)

    def test_case_2188(self):
        operations = [
            dict(tx='a', action='begin'),
            dict(tx='a', action='write', key='k54', value=2188),
            dict(tx='b', action='begin'),
            dict(tx='b', action='read', key='k54'),
            dict(tx='a', action='rollback'),
            dict(tx='b', action='read', key='k54'),
        ]
        result = simulate(operations)
        self.assertEqual(result['metrics']['blocked'], 1)
        self.assertEqual(result['events'][-1]['value'], None)

    def test_case_2189(self):
        operations = [
            dict(tx='a', action='begin'),
            dict(tx='a', action='write', key='k55', value=2189),
            dict(tx='b', action='begin'),
            dict(tx='b', action='read', key='k55'),
            dict(tx='a', action='commit'),
            dict(tx='b', action='read', key='k55'),
        ]
        result = simulate(operations)
        self.assertEqual(result['metrics']['blocked'], 1)
        self.assertEqual(result['events'][-1]['value'], 2189)

    def test_case_2190(self):
        operations = [
            dict(tx='a', action='begin'),
            dict(tx='a', action='write', key='k56', value=2190),
            dict(tx='b', action='begin'),
            dict(tx='b', action='read', key='k56'),
            dict(tx='a', action='rollback'),
            dict(tx='b', action='read', key='k56'),
        ]
        result = simulate(operations)
        self.assertEqual(result['metrics']['blocked'], 1)
        self.assertEqual(result['events'][-1]['value'], None)

    def test_case_2191(self):
        operations = [
            dict(tx='a', action='begin'),
            dict(tx='a', action='write', key='k57', value=2191),
            dict(tx='b', action='begin'),
            dict(tx='b', action='read', key='k57'),
            dict(tx='a', action='commit'),
            dict(tx='b', action='read', key='k57'),
        ]
        result = simulate(operations)
        self.assertEqual(result['metrics']['blocked'], 1)
        self.assertEqual(result['events'][-1]['value'], 2191)

    def test_case_2192(self):
        operations = [
            dict(tx='a', action='begin'),
            dict(tx='a', action='write', key='k58', value=2192),
            dict(tx='b', action='begin'),
            dict(tx='b', action='read', key='k58'),
            dict(tx='a', action='rollback'),
            dict(tx='b', action='read', key='k58'),
        ]
        result = simulate(operations)
        self.assertEqual(result['metrics']['blocked'], 1)
        self.assertEqual(result['events'][-1]['value'], None)

    def test_case_2193(self):
        operations = [
            dict(tx='a', action='begin'),
            dict(tx='a', action='write', key='k59', value=2193),
            dict(tx='b', action='begin'),
            dict(tx='b', action='read', key='k59'),
            dict(tx='a', action='commit'),
            dict(tx='b', action='read', key='k59'),
        ]
        result = simulate(operations)
        self.assertEqual(result['metrics']['blocked'], 1)
        self.assertEqual(result['events'][-1]['value'], 2193)

    def test_case_2194(self):
        operations = [
            dict(tx='a', action='begin'),
            dict(tx='a', action='write', key='k60', value=2194),
            dict(tx='b', action='begin'),
            dict(tx='b', action='read', key='k60'),
            dict(tx='a', action='rollback'),
            dict(tx='b', action='read', key='k60'),
        ]
        result = simulate(operations)
        self.assertEqual(result['metrics']['blocked'], 1)
        self.assertEqual(result['events'][-1]['value'], None)

    def test_case_2195(self):
        operations = [
            dict(tx='a', action='begin'),
            dict(tx='a', action='write', key='k61', value=2195),
            dict(tx='b', action='begin'),
            dict(tx='b', action='read', key='k61'),
            dict(tx='a', action='commit'),
            dict(tx='b', action='read', key='k61'),
        ]
        result = simulate(operations)
        self.assertEqual(result['metrics']['blocked'], 1)
        self.assertEqual(result['events'][-1]['value'], 2195)

    def test_case_2196(self):
        operations = [
            dict(tx='a', action='begin'),
            dict(tx='a', action='write', key='k62', value=2196),
            dict(tx='b', action='begin'),
            dict(tx='b', action='read', key='k62'),
            dict(tx='a', action='rollback'),
            dict(tx='b', action='read', key='k62'),
        ]
        result = simulate(operations)
        self.assertEqual(result['metrics']['blocked'], 1)
        self.assertEqual(result['events'][-1]['value'], None)

    def test_case_2197(self):
        operations = [
            dict(tx='a', action='begin'),
            dict(tx='a', action='write', key='k63', value=2197),
            dict(tx='b', action='begin'),
            dict(tx='b', action='read', key='k63'),
            dict(tx='a', action='commit'),
            dict(tx='b', action='read', key='k63'),
        ]
        result = simulate(operations)
        self.assertEqual(result['metrics']['blocked'], 1)
        self.assertEqual(result['events'][-1]['value'], 2197)

    def test_case_2198(self):
        operations = [
            dict(tx='a', action='begin'),
            dict(tx='a', action='write', key='k64', value=2198),
            dict(tx='b', action='begin'),
            dict(tx='b', action='read', key='k64'),
            dict(tx='a', action='rollback'),
            dict(tx='b', action='read', key='k64'),
        ]
        result = simulate(operations)
        self.assertEqual(result['metrics']['blocked'], 1)
        self.assertEqual(result['events'][-1]['value'], None)

    def test_case_2199(self):
        operations = [
            dict(tx='a', action='begin'),
            dict(tx='a', action='write', key='k65', value=2199),
            dict(tx='b', action='begin'),
            dict(tx='b', action='read', key='k65'),
            dict(tx='a', action='commit'),
            dict(tx='b', action='read', key='k65'),
        ]
        result = simulate(operations)
        self.assertEqual(result['metrics']['blocked'], 1)
        self.assertEqual(result['events'][-1]['value'], 2199)

