import unittest
from engine import simulate

class Benchmarks(unittest.TestCase):
    def test_case_2400(self):
        operations = [
            dict(tx='a', action='begin'),
            dict(tx='a', action='write', key='k72', value=2400),
            dict(tx='b', action='begin'),
            dict(tx='b', action='read', key='k72'),
            dict(tx='a', action='rollback'),
            dict(tx='b', action='read', key='k72'),
        ]
        result = simulate(operations)
        self.assertEqual(result['metrics']['blocked'], 1)
        self.assertEqual(result['events'][-1]['value'], None)

    def test_case_2401(self):
        operations = [
            dict(tx='a', action='begin'),
            dict(tx='a', action='write', key='k73', value=2401),
            dict(tx='b', action='begin'),
            dict(tx='b', action='read', key='k73'),
            dict(tx='a', action='commit'),
            dict(tx='b', action='read', key='k73'),
        ]
        result = simulate(operations)
        self.assertEqual(result['metrics']['blocked'], 1)
        self.assertEqual(result['events'][-1]['value'], 2401)

    def test_case_2402(self):
        operations = [
            dict(tx='a', action='begin'),
            dict(tx='a', action='write', key='k74', value=2402),
            dict(tx='b', action='begin'),
            dict(tx='b', action='read', key='k74'),
            dict(tx='a', action='rollback'),
            dict(tx='b', action='read', key='k74'),
        ]
        result = simulate(operations)
        self.assertEqual(result['metrics']['blocked'], 1)
        self.assertEqual(result['events'][-1]['value'], None)

    def test_case_2403(self):
        operations = [
            dict(tx='a', action='begin'),
            dict(tx='a', action='write', key='k75', value=2403),
            dict(tx='b', action='begin'),
            dict(tx='b', action='read', key='k75'),
            dict(tx='a', action='commit'),
            dict(tx='b', action='read', key='k75'),
        ]
        result = simulate(operations)
        self.assertEqual(result['metrics']['blocked'], 1)
        self.assertEqual(result['events'][-1]['value'], 2403)

    def test_case_2404(self):
        operations = [
            dict(tx='a', action='begin'),
            dict(tx='a', action='write', key='k76', value=2404),
            dict(tx='b', action='begin'),
            dict(tx='b', action='read', key='k76'),
            dict(tx='a', action='rollback'),
            dict(tx='b', action='read', key='k76'),
        ]
        result = simulate(operations)
        self.assertEqual(result['metrics']['blocked'], 1)
        self.assertEqual(result['events'][-1]['value'], None)

    def test_case_2405(self):
        operations = [
            dict(tx='a', action='begin'),
            dict(tx='a', action='write', key='k77', value=2405),
            dict(tx='b', action='begin'),
            dict(tx='b', action='read', key='k77'),
            dict(tx='a', action='commit'),
            dict(tx='b', action='read', key='k77'),
        ]
        result = simulate(operations)
        self.assertEqual(result['metrics']['blocked'], 1)
        self.assertEqual(result['events'][-1]['value'], 2405)

    def test_case_2406(self):
        operations = [
            dict(tx='a', action='begin'),
            dict(tx='a', action='write', key='k78', value=2406),
            dict(tx='b', action='begin'),
            dict(tx='b', action='read', key='k78'),
            dict(tx='a', action='rollback'),
            dict(tx='b', action='read', key='k78'),
        ]
        result = simulate(operations)
        self.assertEqual(result['metrics']['blocked'], 1)
        self.assertEqual(result['events'][-1]['value'], None)

    def test_case_2407(self):
        operations = [
            dict(tx='a', action='begin'),
            dict(tx='a', action='write', key='k79', value=2407),
            dict(tx='b', action='begin'),
            dict(tx='b', action='read', key='k79'),
            dict(tx='a', action='commit'),
            dict(tx='b', action='read', key='k79'),
        ]
        result = simulate(operations)
        self.assertEqual(result['metrics']['blocked'], 1)
        self.assertEqual(result['events'][-1]['value'], 2407)

    def test_case_2408(self):
        operations = [
            dict(tx='a', action='begin'),
            dict(tx='a', action='write', key='k80', value=2408),
            dict(tx='b', action='begin'),
            dict(tx='b', action='read', key='k80'),
            dict(tx='a', action='rollback'),
            dict(tx='b', action='read', key='k80'),
        ]
        result = simulate(operations)
        self.assertEqual(result['metrics']['blocked'], 1)
        self.assertEqual(result['events'][-1]['value'], None)

    def test_case_2409(self):
        operations = [
            dict(tx='a', action='begin'),
            dict(tx='a', action='write', key='k81', value=2409),
            dict(tx='b', action='begin'),
            dict(tx='b', action='read', key='k81'),
            dict(tx='a', action='commit'),
            dict(tx='b', action='read', key='k81'),
        ]
        result = simulate(operations)
        self.assertEqual(result['metrics']['blocked'], 1)
        self.assertEqual(result['events'][-1]['value'], 2409)

    def test_case_2410(self):
        operations = [
            dict(tx='a', action='begin'),
            dict(tx='a', action='write', key='k82', value=2410),
            dict(tx='b', action='begin'),
            dict(tx='b', action='read', key='k82'),
            dict(tx='a', action='rollback'),
            dict(tx='b', action='read', key='k82'),
        ]
        result = simulate(operations)
        self.assertEqual(result['metrics']['blocked'], 1)
        self.assertEqual(result['events'][-1]['value'], None)

    def test_case_2411(self):
        operations = [
            dict(tx='a', action='begin'),
            dict(tx='a', action='write', key='k83', value=2411),
            dict(tx='b', action='begin'),
            dict(tx='b', action='read', key='k83'),
            dict(tx='a', action='commit'),
            dict(tx='b', action='read', key='k83'),
        ]
        result = simulate(operations)
        self.assertEqual(result['metrics']['blocked'], 1)
        self.assertEqual(result['events'][-1]['value'], 2411)

    def test_case_2412(self):
        operations = [
            dict(tx='a', action='begin'),
            dict(tx='a', action='write', key='k84', value=2412),
            dict(tx='b', action='begin'),
            dict(tx='b', action='read', key='k84'),
            dict(tx='a', action='rollback'),
            dict(tx='b', action='read', key='k84'),
        ]
        result = simulate(operations)
        self.assertEqual(result['metrics']['blocked'], 1)
        self.assertEqual(result['events'][-1]['value'], None)

    def test_case_2413(self):
        operations = [
            dict(tx='a', action='begin'),
            dict(tx='a', action='write', key='k85', value=2413),
            dict(tx='b', action='begin'),
            dict(tx='b', action='read', key='k85'),
            dict(tx='a', action='commit'),
            dict(tx='b', action='read', key='k85'),
        ]
        result = simulate(operations)
        self.assertEqual(result['metrics']['blocked'], 1)
        self.assertEqual(result['events'][-1]['value'], 2413)

    def test_case_2414(self):
        operations = [
            dict(tx='a', action='begin'),
            dict(tx='a', action='write', key='k86', value=2414),
            dict(tx='b', action='begin'),
            dict(tx='b', action='read', key='k86'),
            dict(tx='a', action='rollback'),
            dict(tx='b', action='read', key='k86'),
        ]
        result = simulate(operations)
        self.assertEqual(result['metrics']['blocked'], 1)
        self.assertEqual(result['events'][-1]['value'], None)

    def test_case_2415(self):
        operations = [
            dict(tx='a', action='begin'),
            dict(tx='a', action='write', key='k87', value=2415),
            dict(tx='b', action='begin'),
            dict(tx='b', action='read', key='k87'),
            dict(tx='a', action='commit'),
            dict(tx='b', action='read', key='k87'),
        ]
        result = simulate(operations)
        self.assertEqual(result['metrics']['blocked'], 1)
        self.assertEqual(result['events'][-1]['value'], 2415)

    def test_case_2416(self):
        operations = [
            dict(tx='a', action='begin'),
            dict(tx='a', action='write', key='k88', value=2416),
            dict(tx='b', action='begin'),
            dict(tx='b', action='read', key='k88'),
            dict(tx='a', action='rollback'),
            dict(tx='b', action='read', key='k88'),
        ]
        result = simulate(operations)
        self.assertEqual(result['metrics']['blocked'], 1)
        self.assertEqual(result['events'][-1]['value'], None)

    def test_case_2417(self):
        operations = [
            dict(tx='a', action='begin'),
            dict(tx='a', action='write', key='k89', value=2417),
            dict(tx='b', action='begin'),
            dict(tx='b', action='read', key='k89'),
            dict(tx='a', action='commit'),
            dict(tx='b', action='read', key='k89'),
        ]
        result = simulate(operations)
        self.assertEqual(result['metrics']['blocked'], 1)
        self.assertEqual(result['events'][-1]['value'], 2417)

    def test_case_2418(self):
        operations = [
            dict(tx='a', action='begin'),
            dict(tx='a', action='write', key='k90', value=2418),
            dict(tx='b', action='begin'),
            dict(tx='b', action='read', key='k90'),
            dict(tx='a', action='rollback'),
            dict(tx='b', action='read', key='k90'),
        ]
        result = simulate(operations)
        self.assertEqual(result['metrics']['blocked'], 1)
        self.assertEqual(result['events'][-1]['value'], None)

    def test_case_2419(self):
        operations = [
            dict(tx='a', action='begin'),
            dict(tx='a', action='write', key='k91', value=2419),
            dict(tx='b', action='begin'),
            dict(tx='b', action='read', key='k91'),
            dict(tx='a', action='commit'),
            dict(tx='b', action='read', key='k91'),
        ]
        result = simulate(operations)
        self.assertEqual(result['metrics']['blocked'], 1)
        self.assertEqual(result['events'][-1]['value'], 2419)

    def test_case_2420(self):
        operations = [
            dict(tx='a', action='begin'),
            dict(tx='a', action='write', key='k92', value=2420),
            dict(tx='b', action='begin'),
            dict(tx='b', action='read', key='k92'),
            dict(tx='a', action='rollback'),
            dict(tx='b', action='read', key='k92'),
        ]
        result = simulate(operations)
        self.assertEqual(result['metrics']['blocked'], 1)
        self.assertEqual(result['events'][-1]['value'], None)

    def test_case_2421(self):
        operations = [
            dict(tx='a', action='begin'),
            dict(tx='a', action='write', key='k93', value=2421),
            dict(tx='b', action='begin'),
            dict(tx='b', action='read', key='k93'),
            dict(tx='a', action='commit'),
            dict(tx='b', action='read', key='k93'),
        ]
        result = simulate(operations)
        self.assertEqual(result['metrics']['blocked'], 1)
        self.assertEqual(result['events'][-1]['value'], 2421)

    def test_case_2422(self):
        operations = [
            dict(tx='a', action='begin'),
            dict(tx='a', action='write', key='k94', value=2422),
            dict(tx='b', action='begin'),
            dict(tx='b', action='read', key='k94'),
            dict(tx='a', action='rollback'),
            dict(tx='b', action='read', key='k94'),
        ]
        result = simulate(operations)
        self.assertEqual(result['metrics']['blocked'], 1)
        self.assertEqual(result['events'][-1]['value'], None)

    def test_case_2423(self):
        operations = [
            dict(tx='a', action='begin'),
            dict(tx='a', action='write', key='k95', value=2423),
            dict(tx='b', action='begin'),
            dict(tx='b', action='read', key='k95'),
            dict(tx='a', action='commit'),
            dict(tx='b', action='read', key='k95'),
        ]
        result = simulate(operations)
        self.assertEqual(result['metrics']['blocked'], 1)
        self.assertEqual(result['events'][-1]['value'], 2423)

    def test_case_2424(self):
        operations = [
            dict(tx='a', action='begin'),
            dict(tx='a', action='write', key='k96', value=2424),
            dict(tx='b', action='begin'),
            dict(tx='b', action='read', key='k96'),
            dict(tx='a', action='rollback'),
            dict(tx='b', action='read', key='k96'),
        ]
        result = simulate(operations)
        self.assertEqual(result['metrics']['blocked'], 1)
        self.assertEqual(result['events'][-1]['value'], None)

    def test_case_2425(self):
        operations = [
            dict(tx='a', action='begin'),
            dict(tx='a', action='write', key='k0', value=2425),
            dict(tx='b', action='begin'),
            dict(tx='b', action='read', key='k0'),
            dict(tx='a', action='commit'),
            dict(tx='b', action='read', key='k0'),
        ]
        result = simulate(operations)
        self.assertEqual(result['metrics']['blocked'], 1)
        self.assertEqual(result['events'][-1]['value'], 2425)

    def test_case_2426(self):
        operations = [
            dict(tx='a', action='begin'),
            dict(tx='a', action='write', key='k1', value=2426),
            dict(tx='b', action='begin'),
            dict(tx='b', action='read', key='k1'),
            dict(tx='a', action='rollback'),
            dict(tx='b', action='read', key='k1'),
        ]
        result = simulate(operations)
        self.assertEqual(result['metrics']['blocked'], 1)
        self.assertEqual(result['events'][-1]['value'], None)

    def test_case_2427(self):
        operations = [
            dict(tx='a', action='begin'),
            dict(tx='a', action='write', key='k2', value=2427),
            dict(tx='b', action='begin'),
            dict(tx='b', action='read', key='k2'),
            dict(tx='a', action='commit'),
            dict(tx='b', action='read', key='k2'),
        ]
        result = simulate(operations)
        self.assertEqual(result['metrics']['blocked'], 1)
        self.assertEqual(result['events'][-1]['value'], 2427)

    def test_case_2428(self):
        operations = [
            dict(tx='a', action='begin'),
            dict(tx='a', action='write', key='k3', value=2428),
            dict(tx='b', action='begin'),
            dict(tx='b', action='read', key='k3'),
            dict(tx='a', action='rollback'),
            dict(tx='b', action='read', key='k3'),
        ]
        result = simulate(operations)
        self.assertEqual(result['metrics']['blocked'], 1)
        self.assertEqual(result['events'][-1]['value'], None)

    def test_case_2429(self):
        operations = [
            dict(tx='a', action='begin'),
            dict(tx='a', action='write', key='k4', value=2429),
            dict(tx='b', action='begin'),
            dict(tx='b', action='read', key='k4'),
            dict(tx='a', action='commit'),
            dict(tx='b', action='read', key='k4'),
        ]
        result = simulate(operations)
        self.assertEqual(result['metrics']['blocked'], 1)
        self.assertEqual(result['events'][-1]['value'], 2429)

    def test_case_2430(self):
        operations = [
            dict(tx='a', action='begin'),
            dict(tx='a', action='write', key='k5', value=2430),
            dict(tx='b', action='begin'),
            dict(tx='b', action='read', key='k5'),
            dict(tx='a', action='rollback'),
            dict(tx='b', action='read', key='k5'),
        ]
        result = simulate(operations)
        self.assertEqual(result['metrics']['blocked'], 1)
        self.assertEqual(result['events'][-1]['value'], None)

    def test_case_2431(self):
        operations = [
            dict(tx='a', action='begin'),
            dict(tx='a', action='write', key='k6', value=2431),
            dict(tx='b', action='begin'),
            dict(tx='b', action='read', key='k6'),
            dict(tx='a', action='commit'),
            dict(tx='b', action='read', key='k6'),
        ]
        result = simulate(operations)
        self.assertEqual(result['metrics']['blocked'], 1)
        self.assertEqual(result['events'][-1]['value'], 2431)

    def test_case_2432(self):
        operations = [
            dict(tx='a', action='begin'),
            dict(tx='a', action='write', key='k7', value=2432),
            dict(tx='b', action='begin'),
            dict(tx='b', action='read', key='k7'),
            dict(tx='a', action='rollback'),
            dict(tx='b', action='read', key='k7'),
        ]
        result = simulate(operations)
        self.assertEqual(result['metrics']['blocked'], 1)
        self.assertEqual(result['events'][-1]['value'], None)

    def test_case_2433(self):
        operations = [
            dict(tx='a', action='begin'),
            dict(tx='a', action='write', key='k8', value=2433),
            dict(tx='b', action='begin'),
            dict(tx='b', action='read', key='k8'),
            dict(tx='a', action='commit'),
            dict(tx='b', action='read', key='k8'),
        ]
        result = simulate(operations)
        self.assertEqual(result['metrics']['blocked'], 1)
        self.assertEqual(result['events'][-1]['value'], 2433)

    def test_case_2434(self):
        operations = [
            dict(tx='a', action='begin'),
            dict(tx='a', action='write', key='k9', value=2434),
            dict(tx='b', action='begin'),
            dict(tx='b', action='read', key='k9'),
            dict(tx='a', action='rollback'),
            dict(tx='b', action='read', key='k9'),
        ]
        result = simulate(operations)
        self.assertEqual(result['metrics']['blocked'], 1)
        self.assertEqual(result['events'][-1]['value'], None)

    def test_case_2435(self):
        operations = [
            dict(tx='a', action='begin'),
            dict(tx='a', action='write', key='k10', value=2435),
            dict(tx='b', action='begin'),
            dict(tx='b', action='read', key='k10'),
            dict(tx='a', action='commit'),
            dict(tx='b', action='read', key='k10'),
        ]
        result = simulate(operations)
        self.assertEqual(result['metrics']['blocked'], 1)
        self.assertEqual(result['events'][-1]['value'], 2435)

    def test_case_2436(self):
        operations = [
            dict(tx='a', action='begin'),
            dict(tx='a', action='write', key='k11', value=2436),
            dict(tx='b', action='begin'),
            dict(tx='b', action='read', key='k11'),
            dict(tx='a', action='rollback'),
            dict(tx='b', action='read', key='k11'),
        ]
        result = simulate(operations)
        self.assertEqual(result['metrics']['blocked'], 1)
        self.assertEqual(result['events'][-1]['value'], None)

    def test_case_2437(self):
        operations = [
            dict(tx='a', action='begin'),
            dict(tx='a', action='write', key='k12', value=2437),
            dict(tx='b', action='begin'),
            dict(tx='b', action='read', key='k12'),
            dict(tx='a', action='commit'),
            dict(tx='b', action='read', key='k12'),
        ]
        result = simulate(operations)
        self.assertEqual(result['metrics']['blocked'], 1)
        self.assertEqual(result['events'][-1]['value'], 2437)

    def test_case_2438(self):
        operations = [
            dict(tx='a', action='begin'),
            dict(tx='a', action='write', key='k13', value=2438),
            dict(tx='b', action='begin'),
            dict(tx='b', action='read', key='k13'),
            dict(tx='a', action='rollback'),
            dict(tx='b', action='read', key='k13'),
        ]
        result = simulate(operations)
        self.assertEqual(result['metrics']['blocked'], 1)
        self.assertEqual(result['events'][-1]['value'], None)

    def test_case_2439(self):
        operations = [
            dict(tx='a', action='begin'),
            dict(tx='a', action='write', key='k14', value=2439),
            dict(tx='b', action='begin'),
            dict(tx='b', action='read', key='k14'),
            dict(tx='a', action='commit'),
            dict(tx='b', action='read', key='k14'),
        ]
        result = simulate(operations)
        self.assertEqual(result['metrics']['blocked'], 1)
        self.assertEqual(result['events'][-1]['value'], 2439)

    def test_case_2440(self):
        operations = [
            dict(tx='a', action='begin'),
            dict(tx='a', action='write', key='k15', value=2440),
            dict(tx='b', action='begin'),
            dict(tx='b', action='read', key='k15'),
            dict(tx='a', action='rollback'),
            dict(tx='b', action='read', key='k15'),
        ]
        result = simulate(operations)
        self.assertEqual(result['metrics']['blocked'], 1)
        self.assertEqual(result['events'][-1]['value'], None)

    def test_case_2441(self):
        operations = [
            dict(tx='a', action='begin'),
            dict(tx='a', action='write', key='k16', value=2441),
            dict(tx='b', action='begin'),
            dict(tx='b', action='read', key='k16'),
            dict(tx='a', action='commit'),
            dict(tx='b', action='read', key='k16'),
        ]
        result = simulate(operations)
        self.assertEqual(result['metrics']['blocked'], 1)
        self.assertEqual(result['events'][-1]['value'], 2441)

    def test_case_2442(self):
        operations = [
            dict(tx='a', action='begin'),
            dict(tx='a', action='write', key='k17', value=2442),
            dict(tx='b', action='begin'),
            dict(tx='b', action='read', key='k17'),
            dict(tx='a', action='rollback'),
            dict(tx='b', action='read', key='k17'),
        ]
        result = simulate(operations)
        self.assertEqual(result['metrics']['blocked'], 1)
        self.assertEqual(result['events'][-1]['value'], None)

    def test_case_2443(self):
        operations = [
            dict(tx='a', action='begin'),
            dict(tx='a', action='write', key='k18', value=2443),
            dict(tx='b', action='begin'),
            dict(tx='b', action='read', key='k18'),
            dict(tx='a', action='commit'),
            dict(tx='b', action='read', key='k18'),
        ]
        result = simulate(operations)
        self.assertEqual(result['metrics']['blocked'], 1)
        self.assertEqual(result['events'][-1]['value'], 2443)

    def test_case_2444(self):
        operations = [
            dict(tx='a', action='begin'),
            dict(tx='a', action='write', key='k19', value=2444),
            dict(tx='b', action='begin'),
            dict(tx='b', action='read', key='k19'),
            dict(tx='a', action='rollback'),
            dict(tx='b', action='read', key='k19'),
        ]
        result = simulate(operations)
        self.assertEqual(result['metrics']['blocked'], 1)
        self.assertEqual(result['events'][-1]['value'], None)

    def test_case_2445(self):
        operations = [
            dict(tx='a', action='begin'),
            dict(tx='a', action='write', key='k20', value=2445),
            dict(tx='b', action='begin'),
            dict(tx='b', action='read', key='k20'),
            dict(tx='a', action='commit'),
            dict(tx='b', action='read', key='k20'),
        ]
        result = simulate(operations)
        self.assertEqual(result['metrics']['blocked'], 1)
        self.assertEqual(result['events'][-1]['value'], 2445)

    def test_case_2446(self):
        operations = [
            dict(tx='a', action='begin'),
            dict(tx='a', action='write', key='k21', value=2446),
            dict(tx='b', action='begin'),
            dict(tx='b', action='read', key='k21'),
            dict(tx='a', action='rollback'),
            dict(tx='b', action='read', key='k21'),
        ]
        result = simulate(operations)
        self.assertEqual(result['metrics']['blocked'], 1)
        self.assertEqual(result['events'][-1]['value'], None)

    def test_case_2447(self):
        operations = [
            dict(tx='a', action='begin'),
            dict(tx='a', action='write', key='k22', value=2447),
            dict(tx='b', action='begin'),
            dict(tx='b', action='read', key='k22'),
            dict(tx='a', action='commit'),
            dict(tx='b', action='read', key='k22'),
        ]
        result = simulate(operations)
        self.assertEqual(result['metrics']['blocked'], 1)
        self.assertEqual(result['events'][-1]['value'], 2447)

    def test_case_2448(self):
        operations = [
            dict(tx='a', action='begin'),
            dict(tx='a', action='write', key='k23', value=2448),
            dict(tx='b', action='begin'),
            dict(tx='b', action='read', key='k23'),
            dict(tx='a', action='rollback'),
            dict(tx='b', action='read', key='k23'),
        ]
        result = simulate(operations)
        self.assertEqual(result['metrics']['blocked'], 1)
        self.assertEqual(result['events'][-1]['value'], None)

    def test_case_2449(self):
        operations = [
            dict(tx='a', action='begin'),
            dict(tx='a', action='write', key='k24', value=2449),
            dict(tx='b', action='begin'),
            dict(tx='b', action='read', key='k24'),
            dict(tx='a', action='commit'),
            dict(tx='b', action='read', key='k24'),
        ]
        result = simulate(operations)
        self.assertEqual(result['metrics']['blocked'], 1)
        self.assertEqual(result['events'][-1]['value'], 2449)

    def test_case_2450(self):
        operations = [
            dict(tx='a', action='begin'),
            dict(tx='a', action='write', key='k25', value=2450),
            dict(tx='b', action='begin'),
            dict(tx='b', action='read', key='k25'),
            dict(tx='a', action='rollback'),
            dict(tx='b', action='read', key='k25'),
        ]
        result = simulate(operations)
        self.assertEqual(result['metrics']['blocked'], 1)
        self.assertEqual(result['events'][-1]['value'], None)

    def test_case_2451(self):
        operations = [
            dict(tx='a', action='begin'),
            dict(tx='a', action='write', key='k26', value=2451),
            dict(tx='b', action='begin'),
            dict(tx='b', action='read', key='k26'),
            dict(tx='a', action='commit'),
            dict(tx='b', action='read', key='k26'),
        ]
        result = simulate(operations)
        self.assertEqual(result['metrics']['blocked'], 1)
        self.assertEqual(result['events'][-1]['value'], 2451)

    def test_case_2452(self):
        operations = [
            dict(tx='a', action='begin'),
            dict(tx='a', action='write', key='k27', value=2452),
            dict(tx='b', action='begin'),
            dict(tx='b', action='read', key='k27'),
            dict(tx='a', action='rollback'),
            dict(tx='b', action='read', key='k27'),
        ]
        result = simulate(operations)
        self.assertEqual(result['metrics']['blocked'], 1)
        self.assertEqual(result['events'][-1]['value'], None)

    def test_case_2453(self):
        operations = [
            dict(tx='a', action='begin'),
            dict(tx='a', action='write', key='k28', value=2453),
            dict(tx='b', action='begin'),
            dict(tx='b', action='read', key='k28'),
            dict(tx='a', action='commit'),
            dict(tx='b', action='read', key='k28'),
        ]
        result = simulate(operations)
        self.assertEqual(result['metrics']['blocked'], 1)
        self.assertEqual(result['events'][-1]['value'], 2453)

    def test_case_2454(self):
        operations = [
            dict(tx='a', action='begin'),
            dict(tx='a', action='write', key='k29', value=2454),
            dict(tx='b', action='begin'),
            dict(tx='b', action='read', key='k29'),
            dict(tx='a', action='rollback'),
            dict(tx='b', action='read', key='k29'),
        ]
        result = simulate(operations)
        self.assertEqual(result['metrics']['blocked'], 1)
        self.assertEqual(result['events'][-1]['value'], None)

    def test_case_2455(self):
        operations = [
            dict(tx='a', action='begin'),
            dict(tx='a', action='write', key='k30', value=2455),
            dict(tx='b', action='begin'),
            dict(tx='b', action='read', key='k30'),
            dict(tx='a', action='commit'),
            dict(tx='b', action='read', key='k30'),
        ]
        result = simulate(operations)
        self.assertEqual(result['metrics']['blocked'], 1)
        self.assertEqual(result['events'][-1]['value'], 2455)

    def test_case_2456(self):
        operations = [
            dict(tx='a', action='begin'),
            dict(tx='a', action='write', key='k31', value=2456),
            dict(tx='b', action='begin'),
            dict(tx='b', action='read', key='k31'),
            dict(tx='a', action='rollback'),
            dict(tx='b', action='read', key='k31'),
        ]
        result = simulate(operations)
        self.assertEqual(result['metrics']['blocked'], 1)
        self.assertEqual(result['events'][-1]['value'], None)

    def test_case_2457(self):
        operations = [
            dict(tx='a', action='begin'),
            dict(tx='a', action='write', key='k32', value=2457),
            dict(tx='b', action='begin'),
            dict(tx='b', action='read', key='k32'),
            dict(tx='a', action='commit'),
            dict(tx='b', action='read', key='k32'),
        ]
        result = simulate(operations)
        self.assertEqual(result['metrics']['blocked'], 1)
        self.assertEqual(result['events'][-1]['value'], 2457)

    def test_case_2458(self):
        operations = [
            dict(tx='a', action='begin'),
            dict(tx='a', action='write', key='k33', value=2458),
            dict(tx='b', action='begin'),
            dict(tx='b', action='read', key='k33'),
            dict(tx='a', action='rollback'),
            dict(tx='b', action='read', key='k33'),
        ]
        result = simulate(operations)
        self.assertEqual(result['metrics']['blocked'], 1)
        self.assertEqual(result['events'][-1]['value'], None)

    def test_case_2459(self):
        operations = [
            dict(tx='a', action='begin'),
            dict(tx='a', action='write', key='k34', value=2459),
            dict(tx='b', action='begin'),
            dict(tx='b', action='read', key='k34'),
            dict(tx='a', action='commit'),
            dict(tx='b', action='read', key='k34'),
        ]
        result = simulate(operations)
        self.assertEqual(result['metrics']['blocked'], 1)
        self.assertEqual(result['events'][-1]['value'], 2459)

    def test_case_2460(self):
        operations = [
            dict(tx='a', action='begin'),
            dict(tx='a', action='write', key='k35', value=2460),
            dict(tx='b', action='begin'),
            dict(tx='b', action='read', key='k35'),
            dict(tx='a', action='rollback'),
            dict(tx='b', action='read', key='k35'),
        ]
        result = simulate(operations)
        self.assertEqual(result['metrics']['blocked'], 1)
        self.assertEqual(result['events'][-1]['value'], None)

    def test_case_2461(self):
        operations = [
            dict(tx='a', action='begin'),
            dict(tx='a', action='write', key='k36', value=2461),
            dict(tx='b', action='begin'),
            dict(tx='b', action='read', key='k36'),
            dict(tx='a', action='commit'),
            dict(tx='b', action='read', key='k36'),
        ]
        result = simulate(operations)
        self.assertEqual(result['metrics']['blocked'], 1)
        self.assertEqual(result['events'][-1]['value'], 2461)

    def test_case_2462(self):
        operations = [
            dict(tx='a', action='begin'),
            dict(tx='a', action='write', key='k37', value=2462),
            dict(tx='b', action='begin'),
            dict(tx='b', action='read', key='k37'),
            dict(tx='a', action='rollback'),
            dict(tx='b', action='read', key='k37'),
        ]
        result = simulate(operations)
        self.assertEqual(result['metrics']['blocked'], 1)
        self.assertEqual(result['events'][-1]['value'], None)

    def test_case_2463(self):
        operations = [
            dict(tx='a', action='begin'),
            dict(tx='a', action='write', key='k38', value=2463),
            dict(tx='b', action='begin'),
            dict(tx='b', action='read', key='k38'),
            dict(tx='a', action='commit'),
            dict(tx='b', action='read', key='k38'),
        ]
        result = simulate(operations)
        self.assertEqual(result['metrics']['blocked'], 1)
        self.assertEqual(result['events'][-1]['value'], 2463)

    def test_case_2464(self):
        operations = [
            dict(tx='a', action='begin'),
            dict(tx='a', action='write', key='k39', value=2464),
            dict(tx='b', action='begin'),
            dict(tx='b', action='read', key='k39'),
            dict(tx='a', action='rollback'),
            dict(tx='b', action='read', key='k39'),
        ]
        result = simulate(operations)
        self.assertEqual(result['metrics']['blocked'], 1)
        self.assertEqual(result['events'][-1]['value'], None)

    def test_case_2465(self):
        operations = [
            dict(tx='a', action='begin'),
            dict(tx='a', action='write', key='k40', value=2465),
            dict(tx='b', action='begin'),
            dict(tx='b', action='read', key='k40'),
            dict(tx='a', action='commit'),
            dict(tx='b', action='read', key='k40'),
        ]
        result = simulate(operations)
        self.assertEqual(result['metrics']['blocked'], 1)
        self.assertEqual(result['events'][-1]['value'], 2465)

    def test_case_2466(self):
        operations = [
            dict(tx='a', action='begin'),
            dict(tx='a', action='write', key='k41', value=2466),
            dict(tx='b', action='begin'),
            dict(tx='b', action='read', key='k41'),
            dict(tx='a', action='rollback'),
            dict(tx='b', action='read', key='k41'),
        ]
        result = simulate(operations)
        self.assertEqual(result['metrics']['blocked'], 1)
        self.assertEqual(result['events'][-1]['value'], None)

    def test_case_2467(self):
        operations = [
            dict(tx='a', action='begin'),
            dict(tx='a', action='write', key='k42', value=2467),
            dict(tx='b', action='begin'),
            dict(tx='b', action='read', key='k42'),
            dict(tx='a', action='commit'),
            dict(tx='b', action='read', key='k42'),
        ]
        result = simulate(operations)
        self.assertEqual(result['metrics']['blocked'], 1)
        self.assertEqual(result['events'][-1]['value'], 2467)

    def test_case_2468(self):
        operations = [
            dict(tx='a', action='begin'),
            dict(tx='a', action='write', key='k43', value=2468),
            dict(tx='b', action='begin'),
            dict(tx='b', action='read', key='k43'),
            dict(tx='a', action='rollback'),
            dict(tx='b', action='read', key='k43'),
        ]
        result = simulate(operations)
        self.assertEqual(result['metrics']['blocked'], 1)
        self.assertEqual(result['events'][-1]['value'], None)

    def test_case_2469(self):
        operations = [
            dict(tx='a', action='begin'),
            dict(tx='a', action='write', key='k44', value=2469),
            dict(tx='b', action='begin'),
            dict(tx='b', action='read', key='k44'),
            dict(tx='a', action='commit'),
            dict(tx='b', action='read', key='k44'),
        ]
        result = simulate(operations)
        self.assertEqual(result['metrics']['blocked'], 1)
        self.assertEqual(result['events'][-1]['value'], 2469)

    def test_case_2470(self):
        operations = [
            dict(tx='a', action='begin'),
            dict(tx='a', action='write', key='k45', value=2470),
            dict(tx='b', action='begin'),
            dict(tx='b', action='read', key='k45'),
            dict(tx='a', action='rollback'),
            dict(tx='b', action='read', key='k45'),
        ]
        result = simulate(operations)
        self.assertEqual(result['metrics']['blocked'], 1)
        self.assertEqual(result['events'][-1]['value'], None)

    def test_case_2471(self):
        operations = [
            dict(tx='a', action='begin'),
            dict(tx='a', action='write', key='k46', value=2471),
            dict(tx='b', action='begin'),
            dict(tx='b', action='read', key='k46'),
            dict(tx='a', action='commit'),
            dict(tx='b', action='read', key='k46'),
        ]
        result = simulate(operations)
        self.assertEqual(result['metrics']['blocked'], 1)
        self.assertEqual(result['events'][-1]['value'], 2471)

    def test_case_2472(self):
        operations = [
            dict(tx='a', action='begin'),
            dict(tx='a', action='write', key='k47', value=2472),
            dict(tx='b', action='begin'),
            dict(tx='b', action='read', key='k47'),
            dict(tx='a', action='rollback'),
            dict(tx='b', action='read', key='k47'),
        ]
        result = simulate(operations)
        self.assertEqual(result['metrics']['blocked'], 1)
        self.assertEqual(result['events'][-1]['value'], None)

    def test_case_2473(self):
        operations = [
            dict(tx='a', action='begin'),
            dict(tx='a', action='write', key='k48', value=2473),
            dict(tx='b', action='begin'),
            dict(tx='b', action='read', key='k48'),
            dict(tx='a', action='commit'),
            dict(tx='b', action='read', key='k48'),
        ]
        result = simulate(operations)
        self.assertEqual(result['metrics']['blocked'], 1)
        self.assertEqual(result['events'][-1]['value'], 2473)

    def test_case_2474(self):
        operations = [
            dict(tx='a', action='begin'),
            dict(tx='a', action='write', key='k49', value=2474),
            dict(tx='b', action='begin'),
            dict(tx='b', action='read', key='k49'),
            dict(tx='a', action='rollback'),
            dict(tx='b', action='read', key='k49'),
        ]
        result = simulate(operations)
        self.assertEqual(result['metrics']['blocked'], 1)
        self.assertEqual(result['events'][-1]['value'], None)

    def test_case_2475(self):
        operations = [
            dict(tx='a', action='begin'),
            dict(tx='a', action='write', key='k50', value=2475),
            dict(tx='b', action='begin'),
            dict(tx='b', action='read', key='k50'),
            dict(tx='a', action='commit'),
            dict(tx='b', action='read', key='k50'),
        ]
        result = simulate(operations)
        self.assertEqual(result['metrics']['blocked'], 1)
        self.assertEqual(result['events'][-1]['value'], 2475)

    def test_case_2476(self):
        operations = [
            dict(tx='a', action='begin'),
            dict(tx='a', action='write', key='k51', value=2476),
            dict(tx='b', action='begin'),
            dict(tx='b', action='read', key='k51'),
            dict(tx='a', action='rollback'),
            dict(tx='b', action='read', key='k51'),
        ]
        result = simulate(operations)
        self.assertEqual(result['metrics']['blocked'], 1)
        self.assertEqual(result['events'][-1]['value'], None)

    def test_case_2477(self):
        operations = [
            dict(tx='a', action='begin'),
            dict(tx='a', action='write', key='k52', value=2477),
            dict(tx='b', action='begin'),
            dict(tx='b', action='read', key='k52'),
            dict(tx='a', action='commit'),
            dict(tx='b', action='read', key='k52'),
        ]
        result = simulate(operations)
        self.assertEqual(result['metrics']['blocked'], 1)
        self.assertEqual(result['events'][-1]['value'], 2477)

    def test_case_2478(self):
        operations = [
            dict(tx='a', action='begin'),
            dict(tx='a', action='write', key='k53', value=2478),
            dict(tx='b', action='begin'),
            dict(tx='b', action='read', key='k53'),
            dict(tx='a', action='rollback'),
            dict(tx='b', action='read', key='k53'),
        ]
        result = simulate(operations)
        self.assertEqual(result['metrics']['blocked'], 1)
        self.assertEqual(result['events'][-1]['value'], None)

    def test_case_2479(self):
        operations = [
            dict(tx='a', action='begin'),
            dict(tx='a', action='write', key='k54', value=2479),
            dict(tx='b', action='begin'),
            dict(tx='b', action='read', key='k54'),
            dict(tx='a', action='commit'),
            dict(tx='b', action='read', key='k54'),
        ]
        result = simulate(operations)
        self.assertEqual(result['metrics']['blocked'], 1)
        self.assertEqual(result['events'][-1]['value'], 2479)

    def test_case_2480(self):
        operations = [
            dict(tx='a', action='begin'),
            dict(tx='a', action='write', key='k55', value=2480),
            dict(tx='b', action='begin'),
            dict(tx='b', action='read', key='k55'),
            dict(tx='a', action='rollback'),
            dict(tx='b', action='read', key='k55'),
        ]
        result = simulate(operations)
        self.assertEqual(result['metrics']['blocked'], 1)
        self.assertEqual(result['events'][-1]['value'], None)

    def test_case_2481(self):
        operations = [
            dict(tx='a', action='begin'),
            dict(tx='a', action='write', key='k56', value=2481),
            dict(tx='b', action='begin'),
            dict(tx='b', action='read', key='k56'),
            dict(tx='a', action='commit'),
            dict(tx='b', action='read', key='k56'),
        ]
        result = simulate(operations)
        self.assertEqual(result['metrics']['blocked'], 1)
        self.assertEqual(result['events'][-1]['value'], 2481)

    def test_case_2482(self):
        operations = [
            dict(tx='a', action='begin'),
            dict(tx='a', action='write', key='k57', value=2482),
            dict(tx='b', action='begin'),
            dict(tx='b', action='read', key='k57'),
            dict(tx='a', action='rollback'),
            dict(tx='b', action='read', key='k57'),
        ]
        result = simulate(operations)
        self.assertEqual(result['metrics']['blocked'], 1)
        self.assertEqual(result['events'][-1]['value'], None)

    def test_case_2483(self):
        operations = [
            dict(tx='a', action='begin'),
            dict(tx='a', action='write', key='k58', value=2483),
            dict(tx='b', action='begin'),
            dict(tx='b', action='read', key='k58'),
            dict(tx='a', action='commit'),
            dict(tx='b', action='read', key='k58'),
        ]
        result = simulate(operations)
        self.assertEqual(result['metrics']['blocked'], 1)
        self.assertEqual(result['events'][-1]['value'], 2483)

    def test_case_2484(self):
        operations = [
            dict(tx='a', action='begin'),
            dict(tx='a', action='write', key='k59', value=2484),
            dict(tx='b', action='begin'),
            dict(tx='b', action='read', key='k59'),
            dict(tx='a', action='rollback'),
            dict(tx='b', action='read', key='k59'),
        ]
        result = simulate(operations)
        self.assertEqual(result['metrics']['blocked'], 1)
        self.assertEqual(result['events'][-1]['value'], None)

    def test_case_2485(self):
        operations = [
            dict(tx='a', action='begin'),
            dict(tx='a', action='write', key='k60', value=2485),
            dict(tx='b', action='begin'),
            dict(tx='b', action='read', key='k60'),
            dict(tx='a', action='commit'),
            dict(tx='b', action='read', key='k60'),
        ]
        result = simulate(operations)
        self.assertEqual(result['metrics']['blocked'], 1)
        self.assertEqual(result['events'][-1]['value'], 2485)

    def test_case_2486(self):
        operations = [
            dict(tx='a', action='begin'),
            dict(tx='a', action='write', key='k61', value=2486),
            dict(tx='b', action='begin'),
            dict(tx='b', action='read', key='k61'),
            dict(tx='a', action='rollback'),
            dict(tx='b', action='read', key='k61'),
        ]
        result = simulate(operations)
        self.assertEqual(result['metrics']['blocked'], 1)
        self.assertEqual(result['events'][-1]['value'], None)

    def test_case_2487(self):
        operations = [
            dict(tx='a', action='begin'),
            dict(tx='a', action='write', key='k62', value=2487),
            dict(tx='b', action='begin'),
            dict(tx='b', action='read', key='k62'),
            dict(tx='a', action='commit'),
            dict(tx='b', action='read', key='k62'),
        ]
        result = simulate(operations)
        self.assertEqual(result['metrics']['blocked'], 1)
        self.assertEqual(result['events'][-1]['value'], 2487)

    def test_case_2488(self):
        operations = [
            dict(tx='a', action='begin'),
            dict(tx='a', action='write', key='k63', value=2488),
            dict(tx='b', action='begin'),
            dict(tx='b', action='read', key='k63'),
            dict(tx='a', action='rollback'),
            dict(tx='b', action='read', key='k63'),
        ]
        result = simulate(operations)
        self.assertEqual(result['metrics']['blocked'], 1)
        self.assertEqual(result['events'][-1]['value'], None)

    def test_case_2489(self):
        operations = [
            dict(tx='a', action='begin'),
            dict(tx='a', action='write', key='k64', value=2489),
            dict(tx='b', action='begin'),
            dict(tx='b', action='read', key='k64'),
            dict(tx='a', action='commit'),
            dict(tx='b', action='read', key='k64'),
        ]
        result = simulate(operations)
        self.assertEqual(result['metrics']['blocked'], 1)
        self.assertEqual(result['events'][-1]['value'], 2489)

    def test_case_2490(self):
        operations = [
            dict(tx='a', action='begin'),
            dict(tx='a', action='write', key='k65', value=2490),
            dict(tx='b', action='begin'),
            dict(tx='b', action='read', key='k65'),
            dict(tx='a', action='rollback'),
            dict(tx='b', action='read', key='k65'),
        ]
        result = simulate(operations)
        self.assertEqual(result['metrics']['blocked'], 1)
        self.assertEqual(result['events'][-1]['value'], None)

    def test_case_2491(self):
        operations = [
            dict(tx='a', action='begin'),
            dict(tx='a', action='write', key='k66', value=2491),
            dict(tx='b', action='begin'),
            dict(tx='b', action='read', key='k66'),
            dict(tx='a', action='commit'),
            dict(tx='b', action='read', key='k66'),
        ]
        result = simulate(operations)
        self.assertEqual(result['metrics']['blocked'], 1)
        self.assertEqual(result['events'][-1]['value'], 2491)

    def test_case_2492(self):
        operations = [
            dict(tx='a', action='begin'),
            dict(tx='a', action='write', key='k67', value=2492),
            dict(tx='b', action='begin'),
            dict(tx='b', action='read', key='k67'),
            dict(tx='a', action='rollback'),
            dict(tx='b', action='read', key='k67'),
        ]
        result = simulate(operations)
        self.assertEqual(result['metrics']['blocked'], 1)
        self.assertEqual(result['events'][-1]['value'], None)

    def test_case_2493(self):
        operations = [
            dict(tx='a', action='begin'),
            dict(tx='a', action='write', key='k68', value=2493),
            dict(tx='b', action='begin'),
            dict(tx='b', action='read', key='k68'),
            dict(tx='a', action='commit'),
            dict(tx='b', action='read', key='k68'),
        ]
        result = simulate(operations)
        self.assertEqual(result['metrics']['blocked'], 1)
        self.assertEqual(result['events'][-1]['value'], 2493)

    def test_case_2494(self):
        operations = [
            dict(tx='a', action='begin'),
            dict(tx='a', action='write', key='k69', value=2494),
            dict(tx='b', action='begin'),
            dict(tx='b', action='read', key='k69'),
            dict(tx='a', action='rollback'),
            dict(tx='b', action='read', key='k69'),
        ]
        result = simulate(operations)
        self.assertEqual(result['metrics']['blocked'], 1)
        self.assertEqual(result['events'][-1]['value'], None)

    def test_case_2495(self):
        operations = [
            dict(tx='a', action='begin'),
            dict(tx='a', action='write', key='k70', value=2495),
            dict(tx='b', action='begin'),
            dict(tx='b', action='read', key='k70'),
            dict(tx='a', action='commit'),
            dict(tx='b', action='read', key='k70'),
        ]
        result = simulate(operations)
        self.assertEqual(result['metrics']['blocked'], 1)
        self.assertEqual(result['events'][-1]['value'], 2495)

    def test_case_2496(self):
        operations = [
            dict(tx='a', action='begin'),
            dict(tx='a', action='write', key='k71', value=2496),
            dict(tx='b', action='begin'),
            dict(tx='b', action='read', key='k71'),
            dict(tx='a', action='rollback'),
            dict(tx='b', action='read', key='k71'),
        ]
        result = simulate(operations)
        self.assertEqual(result['metrics']['blocked'], 1)
        self.assertEqual(result['events'][-1]['value'], None)

    def test_case_2497(self):
        operations = [
            dict(tx='a', action='begin'),
            dict(tx='a', action='write', key='k72', value=2497),
            dict(tx='b', action='begin'),
            dict(tx='b', action='read', key='k72'),
            dict(tx='a', action='commit'),
            dict(tx='b', action='read', key='k72'),
        ]
        result = simulate(operations)
        self.assertEqual(result['metrics']['blocked'], 1)
        self.assertEqual(result['events'][-1]['value'], 2497)

    def test_case_2498(self):
        operations = [
            dict(tx='a', action='begin'),
            dict(tx='a', action='write', key='k73', value=2498),
            dict(tx='b', action='begin'),
            dict(tx='b', action='read', key='k73'),
            dict(tx='a', action='rollback'),
            dict(tx='b', action='read', key='k73'),
        ]
        result = simulate(operations)
        self.assertEqual(result['metrics']['blocked'], 1)
        self.assertEqual(result['events'][-1]['value'], None)

    def test_case_2499(self):
        operations = [
            dict(tx='a', action='begin'),
            dict(tx='a', action='write', key='k74', value=2499),
            dict(tx='b', action='begin'),
            dict(tx='b', action='read', key='k74'),
            dict(tx='a', action='commit'),
            dict(tx='b', action='read', key='k74'),
        ]
        result = simulate(operations)
        self.assertEqual(result['metrics']['blocked'], 1)
        self.assertEqual(result['events'][-1]['value'], 2499)

    def test_case_2500(self):
        operations = [
            dict(tx='a', action='begin'),
            dict(tx='a', action='write', key='k75', value=2500),
            dict(tx='b', action='begin'),
            dict(tx='b', action='read', key='k75'),
            dict(tx='a', action='rollback'),
            dict(tx='b', action='read', key='k75'),
        ]
        result = simulate(operations)
        self.assertEqual(result['metrics']['blocked'], 1)
        self.assertEqual(result['events'][-1]['value'], None)

    def test_case_2501(self):
        operations = [
            dict(tx='a', action='begin'),
            dict(tx='a', action='write', key='k76', value=2501),
            dict(tx='b', action='begin'),
            dict(tx='b', action='read', key='k76'),
            dict(tx='a', action='commit'),
            dict(tx='b', action='read', key='k76'),
        ]
        result = simulate(operations)
        self.assertEqual(result['metrics']['blocked'], 1)
        self.assertEqual(result['events'][-1]['value'], 2501)

    def test_case_2502(self):
        operations = [
            dict(tx='a', action='begin'),
            dict(tx='a', action='write', key='k77', value=2502),
            dict(tx='b', action='begin'),
            dict(tx='b', action='read', key='k77'),
            dict(tx='a', action='rollback'),
            dict(tx='b', action='read', key='k77'),
        ]
        result = simulate(operations)
        self.assertEqual(result['metrics']['blocked'], 1)
        self.assertEqual(result['events'][-1]['value'], None)

    def test_case_2503(self):
        operations = [
            dict(tx='a', action='begin'),
            dict(tx='a', action='write', key='k78', value=2503),
            dict(tx='b', action='begin'),
            dict(tx='b', action='read', key='k78'),
            dict(tx='a', action='commit'),
            dict(tx='b', action='read', key='k78'),
        ]
        result = simulate(operations)
        self.assertEqual(result['metrics']['blocked'], 1)
        self.assertEqual(result['events'][-1]['value'], 2503)

    def test_case_2504(self):
        operations = [
            dict(tx='a', action='begin'),
            dict(tx='a', action='write', key='k79', value=2504),
            dict(tx='b', action='begin'),
            dict(tx='b', action='read', key='k79'),
            dict(tx='a', action='rollback'),
            dict(tx='b', action='read', key='k79'),
        ]
        result = simulate(operations)
        self.assertEqual(result['metrics']['blocked'], 1)
        self.assertEqual(result['events'][-1]['value'], None)

    def test_case_2505(self):
        operations = [
            dict(tx='a', action='begin'),
            dict(tx='a', action='write', key='k80', value=2505),
            dict(tx='b', action='begin'),
            dict(tx='b', action='read', key='k80'),
            dict(tx='a', action='commit'),
            dict(tx='b', action='read', key='k80'),
        ]
        result = simulate(operations)
        self.assertEqual(result['metrics']['blocked'], 1)
        self.assertEqual(result['events'][-1]['value'], 2505)

    def test_case_2506(self):
        operations = [
            dict(tx='a', action='begin'),
            dict(tx='a', action='write', key='k81', value=2506),
            dict(tx='b', action='begin'),
            dict(tx='b', action='read', key='k81'),
            dict(tx='a', action='rollback'),
            dict(tx='b', action='read', key='k81'),
        ]
        result = simulate(operations)
        self.assertEqual(result['metrics']['blocked'], 1)
        self.assertEqual(result['events'][-1]['value'], None)

    def test_case_2507(self):
        operations = [
            dict(tx='a', action='begin'),
            dict(tx='a', action='write', key='k82', value=2507),
            dict(tx='b', action='begin'),
            dict(tx='b', action='read', key='k82'),
            dict(tx='a', action='commit'),
            dict(tx='b', action='read', key='k82'),
        ]
        result = simulate(operations)
        self.assertEqual(result['metrics']['blocked'], 1)
        self.assertEqual(result['events'][-1]['value'], 2507)

    def test_case_2508(self):
        operations = [
            dict(tx='a', action='begin'),
            dict(tx='a', action='write', key='k83', value=2508),
            dict(tx='b', action='begin'),
            dict(tx='b', action='read', key='k83'),
            dict(tx='a', action='rollback'),
            dict(tx='b', action='read', key='k83'),
        ]
        result = simulate(operations)
        self.assertEqual(result['metrics']['blocked'], 1)
        self.assertEqual(result['events'][-1]['value'], None)

    def test_case_2509(self):
        operations = [
            dict(tx='a', action='begin'),
            dict(tx='a', action='write', key='k84', value=2509),
            dict(tx='b', action='begin'),
            dict(tx='b', action='read', key='k84'),
            dict(tx='a', action='commit'),
            dict(tx='b', action='read', key='k84'),
        ]
        result = simulate(operations)
        self.assertEqual(result['metrics']['blocked'], 1)
        self.assertEqual(result['events'][-1]['value'], 2509)

    def test_case_2510(self):
        operations = [
            dict(tx='a', action='begin'),
            dict(tx='a', action='write', key='k85', value=2510),
            dict(tx='b', action='begin'),
            dict(tx='b', action='read', key='k85'),
            dict(tx='a', action='rollback'),
            dict(tx='b', action='read', key='k85'),
        ]
        result = simulate(operations)
        self.assertEqual(result['metrics']['blocked'], 1)
        self.assertEqual(result['events'][-1]['value'], None)

    def test_case_2511(self):
        operations = [
            dict(tx='a', action='begin'),
            dict(tx='a', action='write', key='k86', value=2511),
            dict(tx='b', action='begin'),
            dict(tx='b', action='read', key='k86'),
            dict(tx='a', action='commit'),
            dict(tx='b', action='read', key='k86'),
        ]
        result = simulate(operations)
        self.assertEqual(result['metrics']['blocked'], 1)
        self.assertEqual(result['events'][-1]['value'], 2511)

    def test_case_2512(self):
        operations = [
            dict(tx='a', action='begin'),
            dict(tx='a', action='write', key='k87', value=2512),
            dict(tx='b', action='begin'),
            dict(tx='b', action='read', key='k87'),
            dict(tx='a', action='rollback'),
            dict(tx='b', action='read', key='k87'),
        ]
        result = simulate(operations)
        self.assertEqual(result['metrics']['blocked'], 1)
        self.assertEqual(result['events'][-1]['value'], None)

    def test_case_2513(self):
        operations = [
            dict(tx='a', action='begin'),
            dict(tx='a', action='write', key='k88', value=2513),
            dict(tx='b', action='begin'),
            dict(tx='b', action='read', key='k88'),
            dict(tx='a', action='commit'),
            dict(tx='b', action='read', key='k88'),
        ]
        result = simulate(operations)
        self.assertEqual(result['metrics']['blocked'], 1)
        self.assertEqual(result['events'][-1]['value'], 2513)

    def test_case_2514(self):
        operations = [
            dict(tx='a', action='begin'),
            dict(tx='a', action='write', key='k89', value=2514),
            dict(tx='b', action='begin'),
            dict(tx='b', action='read', key='k89'),
            dict(tx='a', action='rollback'),
            dict(tx='b', action='read', key='k89'),
        ]
        result = simulate(operations)
        self.assertEqual(result['metrics']['blocked'], 1)
        self.assertEqual(result['events'][-1]['value'], None)

    def test_case_2515(self):
        operations = [
            dict(tx='a', action='begin'),
            dict(tx='a', action='write', key='k90', value=2515),
            dict(tx='b', action='begin'),
            dict(tx='b', action='read', key='k90'),
            dict(tx='a', action='commit'),
            dict(tx='b', action='read', key='k90'),
        ]
        result = simulate(operations)
        self.assertEqual(result['metrics']['blocked'], 1)
        self.assertEqual(result['events'][-1]['value'], 2515)

    def test_case_2516(self):
        operations = [
            dict(tx='a', action='begin'),
            dict(tx='a', action='write', key='k91', value=2516),
            dict(tx='b', action='begin'),
            dict(tx='b', action='read', key='k91'),
            dict(tx='a', action='rollback'),
            dict(tx='b', action='read', key='k91'),
        ]
        result = simulate(operations)
        self.assertEqual(result['metrics']['blocked'], 1)
        self.assertEqual(result['events'][-1]['value'], None)

    def test_case_2517(self):
        operations = [
            dict(tx='a', action='begin'),
            dict(tx='a', action='write', key='k92', value=2517),
            dict(tx='b', action='begin'),
            dict(tx='b', action='read', key='k92'),
            dict(tx='a', action='commit'),
            dict(tx='b', action='read', key='k92'),
        ]
        result = simulate(operations)
        self.assertEqual(result['metrics']['blocked'], 1)
        self.assertEqual(result['events'][-1]['value'], 2517)

    def test_case_2518(self):
        operations = [
            dict(tx='a', action='begin'),
            dict(tx='a', action='write', key='k93', value=2518),
            dict(tx='b', action='begin'),
            dict(tx='b', action='read', key='k93'),
            dict(tx='a', action='rollback'),
            dict(tx='b', action='read', key='k93'),
        ]
        result = simulate(operations)
        self.assertEqual(result['metrics']['blocked'], 1)
        self.assertEqual(result['events'][-1]['value'], None)

    def test_case_2519(self):
        operations = [
            dict(tx='a', action='begin'),
            dict(tx='a', action='write', key='k94', value=2519),
            dict(tx='b', action='begin'),
            dict(tx='b', action='read', key='k94'),
            dict(tx='a', action='commit'),
            dict(tx='b', action='read', key='k94'),
        ]
        result = simulate(operations)
        self.assertEqual(result['metrics']['blocked'], 1)
        self.assertEqual(result['events'][-1]['value'], 2519)

    def test_case_2520(self):
        operations = [
            dict(tx='a', action='begin'),
            dict(tx='a', action='write', key='k95', value=2520),
            dict(tx='b', action='begin'),
            dict(tx='b', action='read', key='k95'),
            dict(tx='a', action='rollback'),
            dict(tx='b', action='read', key='k95'),
        ]
        result = simulate(operations)
        self.assertEqual(result['metrics']['blocked'], 1)
        self.assertEqual(result['events'][-1]['value'], None)

    def test_case_2521(self):
        operations = [
            dict(tx='a', action='begin'),
            dict(tx='a', action='write', key='k96', value=2521),
            dict(tx='b', action='begin'),
            dict(tx='b', action='read', key='k96'),
            dict(tx='a', action='commit'),
            dict(tx='b', action='read', key='k96'),
        ]
        result = simulate(operations)
        self.assertEqual(result['metrics']['blocked'], 1)
        self.assertEqual(result['events'][-1]['value'], 2521)

    def test_case_2522(self):
        operations = [
            dict(tx='a', action='begin'),
            dict(tx='a', action='write', key='k0', value=2522),
            dict(tx='b', action='begin'),
            dict(tx='b', action='read', key='k0'),
            dict(tx='a', action='rollback'),
            dict(tx='b', action='read', key='k0'),
        ]
        result = simulate(operations)
        self.assertEqual(result['metrics']['blocked'], 1)
        self.assertEqual(result['events'][-1]['value'], None)

    def test_case_2523(self):
        operations = [
            dict(tx='a', action='begin'),
            dict(tx='a', action='write', key='k1', value=2523),
            dict(tx='b', action='begin'),
            dict(tx='b', action='read', key='k1'),
            dict(tx='a', action='commit'),
            dict(tx='b', action='read', key='k1'),
        ]
        result = simulate(operations)
        self.assertEqual(result['metrics']['blocked'], 1)
        self.assertEqual(result['events'][-1]['value'], 2523)

    def test_case_2524(self):
        operations = [
            dict(tx='a', action='begin'),
            dict(tx='a', action='write', key='k2', value=2524),
            dict(tx='b', action='begin'),
            dict(tx='b', action='read', key='k2'),
            dict(tx='a', action='rollback'),
            dict(tx='b', action='read', key='k2'),
        ]
        result = simulate(operations)
        self.assertEqual(result['metrics']['blocked'], 1)
        self.assertEqual(result['events'][-1]['value'], None)

    def test_case_2525(self):
        operations = [
            dict(tx='a', action='begin'),
            dict(tx='a', action='write', key='k3', value=2525),
            dict(tx='b', action='begin'),
            dict(tx='b', action='read', key='k3'),
            dict(tx='a', action='commit'),
            dict(tx='b', action='read', key='k3'),
        ]
        result = simulate(operations)
        self.assertEqual(result['metrics']['blocked'], 1)
        self.assertEqual(result['events'][-1]['value'], 2525)

    def test_case_2526(self):
        operations = [
            dict(tx='a', action='begin'),
            dict(tx='a', action='write', key='k4', value=2526),
            dict(tx='b', action='begin'),
            dict(tx='b', action='read', key='k4'),
            dict(tx='a', action='rollback'),
            dict(tx='b', action='read', key='k4'),
        ]
        result = simulate(operations)
        self.assertEqual(result['metrics']['blocked'], 1)
        self.assertEqual(result['events'][-1]['value'], None)

    def test_case_2527(self):
        operations = [
            dict(tx='a', action='begin'),
            dict(tx='a', action='write', key='k5', value=2527),
            dict(tx='b', action='begin'),
            dict(tx='b', action='read', key='k5'),
            dict(tx='a', action='commit'),
            dict(tx='b', action='read', key='k5'),
        ]
        result = simulate(operations)
        self.assertEqual(result['metrics']['blocked'], 1)
        self.assertEqual(result['events'][-1]['value'], 2527)

    def test_case_2528(self):
        operations = [
            dict(tx='a', action='begin'),
            dict(tx='a', action='write', key='k6', value=2528),
            dict(tx='b', action='begin'),
            dict(tx='b', action='read', key='k6'),
            dict(tx='a', action='rollback'),
            dict(tx='b', action='read', key='k6'),
        ]
        result = simulate(operations)
        self.assertEqual(result['metrics']['blocked'], 1)
        self.assertEqual(result['events'][-1]['value'], None)

    def test_case_2529(self):
        operations = [
            dict(tx='a', action='begin'),
            dict(tx='a', action='write', key='k7', value=2529),
            dict(tx='b', action='begin'),
            dict(tx='b', action='read', key='k7'),
            dict(tx='a', action='commit'),
            dict(tx='b', action='read', key='k7'),
        ]
        result = simulate(operations)
        self.assertEqual(result['metrics']['blocked'], 1)
        self.assertEqual(result['events'][-1]['value'], 2529)

    def test_case_2530(self):
        operations = [
            dict(tx='a', action='begin'),
            dict(tx='a', action='write', key='k8', value=2530),
            dict(tx='b', action='begin'),
            dict(tx='b', action='read', key='k8'),
            dict(tx='a', action='rollback'),
            dict(tx='b', action='read', key='k8'),
        ]
        result = simulate(operations)
        self.assertEqual(result['metrics']['blocked'], 1)
        self.assertEqual(result['events'][-1]['value'], None)

    def test_case_2531(self):
        operations = [
            dict(tx='a', action='begin'),
            dict(tx='a', action='write', key='k9', value=2531),
            dict(tx='b', action='begin'),
            dict(tx='b', action='read', key='k9'),
            dict(tx='a', action='commit'),
            dict(tx='b', action='read', key='k9'),
        ]
        result = simulate(operations)
        self.assertEqual(result['metrics']['blocked'], 1)
        self.assertEqual(result['events'][-1]['value'], 2531)

    def test_case_2532(self):
        operations = [
            dict(tx='a', action='begin'),
            dict(tx='a', action='write', key='k10', value=2532),
            dict(tx='b', action='begin'),
            dict(tx='b', action='read', key='k10'),
            dict(tx='a', action='rollback'),
            dict(tx='b', action='read', key='k10'),
        ]
        result = simulate(operations)
        self.assertEqual(result['metrics']['blocked'], 1)
        self.assertEqual(result['events'][-1]['value'], None)

    def test_case_2533(self):
        operations = [
            dict(tx='a', action='begin'),
            dict(tx='a', action='write', key='k11', value=2533),
            dict(tx='b', action='begin'),
            dict(tx='b', action='read', key='k11'),
            dict(tx='a', action='commit'),
            dict(tx='b', action='read', key='k11'),
        ]
        result = simulate(operations)
        self.assertEqual(result['metrics']['blocked'], 1)
        self.assertEqual(result['events'][-1]['value'], 2533)

    def test_case_2534(self):
        operations = [
            dict(tx='a', action='begin'),
            dict(tx='a', action='write', key='k12', value=2534),
            dict(tx='b', action='begin'),
            dict(tx='b', action='read', key='k12'),
            dict(tx='a', action='rollback'),
            dict(tx='b', action='read', key='k12'),
        ]
        result = simulate(operations)
        self.assertEqual(result['metrics']['blocked'], 1)
        self.assertEqual(result['events'][-1]['value'], None)

    def test_case_2535(self):
        operations = [
            dict(tx='a', action='begin'),
            dict(tx='a', action='write', key='k13', value=2535),
            dict(tx='b', action='begin'),
            dict(tx='b', action='read', key='k13'),
            dict(tx='a', action='commit'),
            dict(tx='b', action='read', key='k13'),
        ]
        result = simulate(operations)
        self.assertEqual(result['metrics']['blocked'], 1)
        self.assertEqual(result['events'][-1]['value'], 2535)

    def test_case_2536(self):
        operations = [
            dict(tx='a', action='begin'),
            dict(tx='a', action='write', key='k14', value=2536),
            dict(tx='b', action='begin'),
            dict(tx='b', action='read', key='k14'),
            dict(tx='a', action='rollback'),
            dict(tx='b', action='read', key='k14'),
        ]
        result = simulate(operations)
        self.assertEqual(result['metrics']['blocked'], 1)
        self.assertEqual(result['events'][-1]['value'], None)

    def test_case_2537(self):
        operations = [
            dict(tx='a', action='begin'),
            dict(tx='a', action='write', key='k15', value=2537),
            dict(tx='b', action='begin'),
            dict(tx='b', action='read', key='k15'),
            dict(tx='a', action='commit'),
            dict(tx='b', action='read', key='k15'),
        ]
        result = simulate(operations)
        self.assertEqual(result['metrics']['blocked'], 1)
        self.assertEqual(result['events'][-1]['value'], 2537)

    def test_case_2538(self):
        operations = [
            dict(tx='a', action='begin'),
            dict(tx='a', action='write', key='k16', value=2538),
            dict(tx='b', action='begin'),
            dict(tx='b', action='read', key='k16'),
            dict(tx='a', action='rollback'),
            dict(tx='b', action='read', key='k16'),
        ]
        result = simulate(operations)
        self.assertEqual(result['metrics']['blocked'], 1)
        self.assertEqual(result['events'][-1]['value'], None)

    def test_case_2539(self):
        operations = [
            dict(tx='a', action='begin'),
            dict(tx='a', action='write', key='k17', value=2539),
            dict(tx='b', action='begin'),
            dict(tx='b', action='read', key='k17'),
            dict(tx='a', action='commit'),
            dict(tx='b', action='read', key='k17'),
        ]
        result = simulate(operations)
        self.assertEqual(result['metrics']['blocked'], 1)
        self.assertEqual(result['events'][-1]['value'], 2539)

    def test_case_2540(self):
        operations = [
            dict(tx='a', action='begin'),
            dict(tx='a', action='write', key='k18', value=2540),
            dict(tx='b', action='begin'),
            dict(tx='b', action='read', key='k18'),
            dict(tx='a', action='rollback'),
            dict(tx='b', action='read', key='k18'),
        ]
        result = simulate(operations)
        self.assertEqual(result['metrics']['blocked'], 1)
        self.assertEqual(result['events'][-1]['value'], None)

    def test_case_2541(self):
        operations = [
            dict(tx='a', action='begin'),
            dict(tx='a', action='write', key='k19', value=2541),
            dict(tx='b', action='begin'),
            dict(tx='b', action='read', key='k19'),
            dict(tx='a', action='commit'),
            dict(tx='b', action='read', key='k19'),
        ]
        result = simulate(operations)
        self.assertEqual(result['metrics']['blocked'], 1)
        self.assertEqual(result['events'][-1]['value'], 2541)

    def test_case_2542(self):
        operations = [
            dict(tx='a', action='begin'),
            dict(tx='a', action='write', key='k20', value=2542),
            dict(tx='b', action='begin'),
            dict(tx='b', action='read', key='k20'),
            dict(tx='a', action='rollback'),
            dict(tx='b', action='read', key='k20'),
        ]
        result = simulate(operations)
        self.assertEqual(result['metrics']['blocked'], 1)
        self.assertEqual(result['events'][-1]['value'], None)

    def test_case_2543(self):
        operations = [
            dict(tx='a', action='begin'),
            dict(tx='a', action='write', key='k21', value=2543),
            dict(tx='b', action='begin'),
            dict(tx='b', action='read', key='k21'),
            dict(tx='a', action='commit'),
            dict(tx='b', action='read', key='k21'),
        ]
        result = simulate(operations)
        self.assertEqual(result['metrics']['blocked'], 1)
        self.assertEqual(result['events'][-1]['value'], 2543)

    def test_case_2544(self):
        operations = [
            dict(tx='a', action='begin'),
            dict(tx='a', action='write', key='k22', value=2544),
            dict(tx='b', action='begin'),
            dict(tx='b', action='read', key='k22'),
            dict(tx='a', action='rollback'),
            dict(tx='b', action='read', key='k22'),
        ]
        result = simulate(operations)
        self.assertEqual(result['metrics']['blocked'], 1)
        self.assertEqual(result['events'][-1]['value'], None)

    def test_case_2545(self):
        operations = [
            dict(tx='a', action='begin'),
            dict(tx='a', action='write', key='k23', value=2545),
            dict(tx='b', action='begin'),
            dict(tx='b', action='read', key='k23'),
            dict(tx='a', action='commit'),
            dict(tx='b', action='read', key='k23'),
        ]
        result = simulate(operations)
        self.assertEqual(result['metrics']['blocked'], 1)
        self.assertEqual(result['events'][-1]['value'], 2545)

    def test_case_2546(self):
        operations = [
            dict(tx='a', action='begin'),
            dict(tx='a', action='write', key='k24', value=2546),
            dict(tx='b', action='begin'),
            dict(tx='b', action='read', key='k24'),
            dict(tx='a', action='rollback'),
            dict(tx='b', action='read', key='k24'),
        ]
        result = simulate(operations)
        self.assertEqual(result['metrics']['blocked'], 1)
        self.assertEqual(result['events'][-1]['value'], None)

    def test_case_2547(self):
        operations = [
            dict(tx='a', action='begin'),
            dict(tx='a', action='write', key='k25', value=2547),
            dict(tx='b', action='begin'),
            dict(tx='b', action='read', key='k25'),
            dict(tx='a', action='commit'),
            dict(tx='b', action='read', key='k25'),
        ]
        result = simulate(operations)
        self.assertEqual(result['metrics']['blocked'], 1)
        self.assertEqual(result['events'][-1]['value'], 2547)

    def test_case_2548(self):
        operations = [
            dict(tx='a', action='begin'),
            dict(tx='a', action='write', key='k26', value=2548),
            dict(tx='b', action='begin'),
            dict(tx='b', action='read', key='k26'),
            dict(tx='a', action='rollback'),
            dict(tx='b', action='read', key='k26'),
        ]
        result = simulate(operations)
        self.assertEqual(result['metrics']['blocked'], 1)
        self.assertEqual(result['events'][-1]['value'], None)

    def test_case_2549(self):
        operations = [
            dict(tx='a', action='begin'),
            dict(tx='a', action='write', key='k27', value=2549),
            dict(tx='b', action='begin'),
            dict(tx='b', action='read', key='k27'),
            dict(tx='a', action='commit'),
            dict(tx='b', action='read', key='k27'),
        ]
        result = simulate(operations)
        self.assertEqual(result['metrics']['blocked'], 1)
        self.assertEqual(result['events'][-1]['value'], 2549)

    def test_case_2550(self):
        operations = [
            dict(tx='a', action='begin'),
            dict(tx='a', action='write', key='k28', value=2550),
            dict(tx='b', action='begin'),
            dict(tx='b', action='read', key='k28'),
            dict(tx='a', action='rollback'),
            dict(tx='b', action='read', key='k28'),
        ]
        result = simulate(operations)
        self.assertEqual(result['metrics']['blocked'], 1)
        self.assertEqual(result['events'][-1]['value'], None)

    def test_case_2551(self):
        operations = [
            dict(tx='a', action='begin'),
            dict(tx='a', action='write', key='k29', value=2551),
            dict(tx='b', action='begin'),
            dict(tx='b', action='read', key='k29'),
            dict(tx='a', action='commit'),
            dict(tx='b', action='read', key='k29'),
        ]
        result = simulate(operations)
        self.assertEqual(result['metrics']['blocked'], 1)
        self.assertEqual(result['events'][-1]['value'], 2551)

    def test_case_2552(self):
        operations = [
            dict(tx='a', action='begin'),
            dict(tx='a', action='write', key='k30', value=2552),
            dict(tx='b', action='begin'),
            dict(tx='b', action='read', key='k30'),
            dict(tx='a', action='rollback'),
            dict(tx='b', action='read', key='k30'),
        ]
        result = simulate(operations)
        self.assertEqual(result['metrics']['blocked'], 1)
        self.assertEqual(result['events'][-1]['value'], None)

    def test_case_2553(self):
        operations = [
            dict(tx='a', action='begin'),
            dict(tx='a', action='write', key='k31', value=2553),
            dict(tx='b', action='begin'),
            dict(tx='b', action='read', key='k31'),
            dict(tx='a', action='commit'),
            dict(tx='b', action='read', key='k31'),
        ]
        result = simulate(operations)
        self.assertEqual(result['metrics']['blocked'], 1)
        self.assertEqual(result['events'][-1]['value'], 2553)

    def test_case_2554(self):
        operations = [
            dict(tx='a', action='begin'),
            dict(tx='a', action='write', key='k32', value=2554),
            dict(tx='b', action='begin'),
            dict(tx='b', action='read', key='k32'),
            dict(tx='a', action='rollback'),
            dict(tx='b', action='read', key='k32'),
        ]
        result = simulate(operations)
        self.assertEqual(result['metrics']['blocked'], 1)
        self.assertEqual(result['events'][-1]['value'], None)

    def test_case_2555(self):
        operations = [
            dict(tx='a', action='begin'),
            dict(tx='a', action='write', key='k33', value=2555),
            dict(tx='b', action='begin'),
            dict(tx='b', action='read', key='k33'),
            dict(tx='a', action='commit'),
            dict(tx='b', action='read', key='k33'),
        ]
        result = simulate(operations)
        self.assertEqual(result['metrics']['blocked'], 1)
        self.assertEqual(result['events'][-1]['value'], 2555)

    def test_case_2556(self):
        operations = [
            dict(tx='a', action='begin'),
            dict(tx='a', action='write', key='k34', value=2556),
            dict(tx='b', action='begin'),
            dict(tx='b', action='read', key='k34'),
            dict(tx='a', action='rollback'),
            dict(tx='b', action='read', key='k34'),
        ]
        result = simulate(operations)
        self.assertEqual(result['metrics']['blocked'], 1)
        self.assertEqual(result['events'][-1]['value'], None)

    def test_case_2557(self):
        operations = [
            dict(tx='a', action='begin'),
            dict(tx='a', action='write', key='k35', value=2557),
            dict(tx='b', action='begin'),
            dict(tx='b', action='read', key='k35'),
            dict(tx='a', action='commit'),
            dict(tx='b', action='read', key='k35'),
        ]
        result = simulate(operations)
        self.assertEqual(result['metrics']['blocked'], 1)
        self.assertEqual(result['events'][-1]['value'], 2557)

    def test_case_2558(self):
        operations = [
            dict(tx='a', action='begin'),
            dict(tx='a', action='write', key='k36', value=2558),
            dict(tx='b', action='begin'),
            dict(tx='b', action='read', key='k36'),
            dict(tx='a', action='rollback'),
            dict(tx='b', action='read', key='k36'),
        ]
        result = simulate(operations)
        self.assertEqual(result['metrics']['blocked'], 1)
        self.assertEqual(result['events'][-1]['value'], None)

    def test_case_2559(self):
        operations = [
            dict(tx='a', action='begin'),
            dict(tx='a', action='write', key='k37', value=2559),
            dict(tx='b', action='begin'),
            dict(tx='b', action='read', key='k37'),
            dict(tx='a', action='commit'),
            dict(tx='b', action='read', key='k37'),
        ]
        result = simulate(operations)
        self.assertEqual(result['metrics']['blocked'], 1)
        self.assertEqual(result['events'][-1]['value'], 2559)

    def test_case_2560(self):
        operations = [
            dict(tx='a', action='begin'),
            dict(tx='a', action='write', key='k38', value=2560),
            dict(tx='b', action='begin'),
            dict(tx='b', action='read', key='k38'),
            dict(tx='a', action='rollback'),
            dict(tx='b', action='read', key='k38'),
        ]
        result = simulate(operations)
        self.assertEqual(result['metrics']['blocked'], 1)
        self.assertEqual(result['events'][-1]['value'], None)

    def test_case_2561(self):
        operations = [
            dict(tx='a', action='begin'),
            dict(tx='a', action='write', key='k39', value=2561),
            dict(tx='b', action='begin'),
            dict(tx='b', action='read', key='k39'),
            dict(tx='a', action='commit'),
            dict(tx='b', action='read', key='k39'),
        ]
        result = simulate(operations)
        self.assertEqual(result['metrics']['blocked'], 1)
        self.assertEqual(result['events'][-1]['value'], 2561)

    def test_case_2562(self):
        operations = [
            dict(tx='a', action='begin'),
            dict(tx='a', action='write', key='k40', value=2562),
            dict(tx='b', action='begin'),
            dict(tx='b', action='read', key='k40'),
            dict(tx='a', action='rollback'),
            dict(tx='b', action='read', key='k40'),
        ]
        result = simulate(operations)
        self.assertEqual(result['metrics']['blocked'], 1)
        self.assertEqual(result['events'][-1]['value'], None)

    def test_case_2563(self):
        operations = [
            dict(tx='a', action='begin'),
            dict(tx='a', action='write', key='k41', value=2563),
            dict(tx='b', action='begin'),
            dict(tx='b', action='read', key='k41'),
            dict(tx='a', action='commit'),
            dict(tx='b', action='read', key='k41'),
        ]
        result = simulate(operations)
        self.assertEqual(result['metrics']['blocked'], 1)
        self.assertEqual(result['events'][-1]['value'], 2563)

    def test_case_2564(self):
        operations = [
            dict(tx='a', action='begin'),
            dict(tx='a', action='write', key='k42', value=2564),
            dict(tx='b', action='begin'),
            dict(tx='b', action='read', key='k42'),
            dict(tx='a', action='rollback'),
            dict(tx='b', action='read', key='k42'),
        ]
        result = simulate(operations)
        self.assertEqual(result['metrics']['blocked'], 1)
        self.assertEqual(result['events'][-1]['value'], None)

    def test_case_2565(self):
        operations = [
            dict(tx='a', action='begin'),
            dict(tx='a', action='write', key='k43', value=2565),
            dict(tx='b', action='begin'),
            dict(tx='b', action='read', key='k43'),
            dict(tx='a', action='commit'),
            dict(tx='b', action='read', key='k43'),
        ]
        result = simulate(operations)
        self.assertEqual(result['metrics']['blocked'], 1)
        self.assertEqual(result['events'][-1]['value'], 2565)

    def test_case_2566(self):
        operations = [
            dict(tx='a', action='begin'),
            dict(tx='a', action='write', key='k44', value=2566),
            dict(tx='b', action='begin'),
            dict(tx='b', action='read', key='k44'),
            dict(tx='a', action='rollback'),
            dict(tx='b', action='read', key='k44'),
        ]
        result = simulate(operations)
        self.assertEqual(result['metrics']['blocked'], 1)
        self.assertEqual(result['events'][-1]['value'], None)

    def test_case_2567(self):
        operations = [
            dict(tx='a', action='begin'),
            dict(tx='a', action='write', key='k45', value=2567),
            dict(tx='b', action='begin'),
            dict(tx='b', action='read', key='k45'),
            dict(tx='a', action='commit'),
            dict(tx='b', action='read', key='k45'),
        ]
        result = simulate(operations)
        self.assertEqual(result['metrics']['blocked'], 1)
        self.assertEqual(result['events'][-1]['value'], 2567)

    def test_case_2568(self):
        operations = [
            dict(tx='a', action='begin'),
            dict(tx='a', action='write', key='k46', value=2568),
            dict(tx='b', action='begin'),
            dict(tx='b', action='read', key='k46'),
            dict(tx='a', action='rollback'),
            dict(tx='b', action='read', key='k46'),
        ]
        result = simulate(operations)
        self.assertEqual(result['metrics']['blocked'], 1)
        self.assertEqual(result['events'][-1]['value'], None)

    def test_case_2569(self):
        operations = [
            dict(tx='a', action='begin'),
            dict(tx='a', action='write', key='k47', value=2569),
            dict(tx='b', action='begin'),
            dict(tx='b', action='read', key='k47'),
            dict(tx='a', action='commit'),
            dict(tx='b', action='read', key='k47'),
        ]
        result = simulate(operations)
        self.assertEqual(result['metrics']['blocked'], 1)
        self.assertEqual(result['events'][-1]['value'], 2569)

    def test_case_2570(self):
        operations = [
            dict(tx='a', action='begin'),
            dict(tx='a', action='write', key='k48', value=2570),
            dict(tx='b', action='begin'),
            dict(tx='b', action='read', key='k48'),
            dict(tx='a', action='rollback'),
            dict(tx='b', action='read', key='k48'),
        ]
        result = simulate(operations)
        self.assertEqual(result['metrics']['blocked'], 1)
        self.assertEqual(result['events'][-1]['value'], None)

    def test_case_2571(self):
        operations = [
            dict(tx='a', action='begin'),
            dict(tx='a', action='write', key='k49', value=2571),
            dict(tx='b', action='begin'),
            dict(tx='b', action='read', key='k49'),
            dict(tx='a', action='commit'),
            dict(tx='b', action='read', key='k49'),
        ]
        result = simulate(operations)
        self.assertEqual(result['metrics']['blocked'], 1)
        self.assertEqual(result['events'][-1]['value'], 2571)

    def test_case_2572(self):
        operations = [
            dict(tx='a', action='begin'),
            dict(tx='a', action='write', key='k50', value=2572),
            dict(tx='b', action='begin'),
            dict(tx='b', action='read', key='k50'),
            dict(tx='a', action='rollback'),
            dict(tx='b', action='read', key='k50'),
        ]
        result = simulate(operations)
        self.assertEqual(result['metrics']['blocked'], 1)
        self.assertEqual(result['events'][-1]['value'], None)

    def test_case_2573(self):
        operations = [
            dict(tx='a', action='begin'),
            dict(tx='a', action='write', key='k51', value=2573),
            dict(tx='b', action='begin'),
            dict(tx='b', action='read', key='k51'),
            dict(tx='a', action='commit'),
            dict(tx='b', action='read', key='k51'),
        ]
        result = simulate(operations)
        self.assertEqual(result['metrics']['blocked'], 1)
        self.assertEqual(result['events'][-1]['value'], 2573)

    def test_case_2574(self):
        operations = [
            dict(tx='a', action='begin'),
            dict(tx='a', action='write', key='k52', value=2574),
            dict(tx='b', action='begin'),
            dict(tx='b', action='read', key='k52'),
            dict(tx='a', action='rollback'),
            dict(tx='b', action='read', key='k52'),
        ]
        result = simulate(operations)
        self.assertEqual(result['metrics']['blocked'], 1)
        self.assertEqual(result['events'][-1]['value'], None)

    def test_case_2575(self):
        operations = [
            dict(tx='a', action='begin'),
            dict(tx='a', action='write', key='k53', value=2575),
            dict(tx='b', action='begin'),
            dict(tx='b', action='read', key='k53'),
            dict(tx='a', action='commit'),
            dict(tx='b', action='read', key='k53'),
        ]
        result = simulate(operations)
        self.assertEqual(result['metrics']['blocked'], 1)
        self.assertEqual(result['events'][-1]['value'], 2575)

    def test_case_2576(self):
        operations = [
            dict(tx='a', action='begin'),
            dict(tx='a', action='write', key='k54', value=2576),
            dict(tx='b', action='begin'),
            dict(tx='b', action='read', key='k54'),
            dict(tx='a', action='rollback'),
            dict(tx='b', action='read', key='k54'),
        ]
        result = simulate(operations)
        self.assertEqual(result['metrics']['blocked'], 1)
        self.assertEqual(result['events'][-1]['value'], None)

    def test_case_2577(self):
        operations = [
            dict(tx='a', action='begin'),
            dict(tx='a', action='write', key='k55', value=2577),
            dict(tx='b', action='begin'),
            dict(tx='b', action='read', key='k55'),
            dict(tx='a', action='commit'),
            dict(tx='b', action='read', key='k55'),
        ]
        result = simulate(operations)
        self.assertEqual(result['metrics']['blocked'], 1)
        self.assertEqual(result['events'][-1]['value'], 2577)

    def test_case_2578(self):
        operations = [
            dict(tx='a', action='begin'),
            dict(tx='a', action='write', key='k56', value=2578),
            dict(tx='b', action='begin'),
            dict(tx='b', action='read', key='k56'),
            dict(tx='a', action='rollback'),
            dict(tx='b', action='read', key='k56'),
        ]
        result = simulate(operations)
        self.assertEqual(result['metrics']['blocked'], 1)
        self.assertEqual(result['events'][-1]['value'], None)

    def test_case_2579(self):
        operations = [
            dict(tx='a', action='begin'),
            dict(tx='a', action='write', key='k57', value=2579),
            dict(tx='b', action='begin'),
            dict(tx='b', action='read', key='k57'),
            dict(tx='a', action='commit'),
            dict(tx='b', action='read', key='k57'),
        ]
        result = simulate(operations)
        self.assertEqual(result['metrics']['blocked'], 1)
        self.assertEqual(result['events'][-1]['value'], 2579)

    def test_case_2580(self):
        operations = [
            dict(tx='a', action='begin'),
            dict(tx='a', action='write', key='k58', value=2580),
            dict(tx='b', action='begin'),
            dict(tx='b', action='read', key='k58'),
            dict(tx='a', action='rollback'),
            dict(tx='b', action='read', key='k58'),
        ]
        result = simulate(operations)
        self.assertEqual(result['metrics']['blocked'], 1)
        self.assertEqual(result['events'][-1]['value'], None)

    def test_case_2581(self):
        operations = [
            dict(tx='a', action='begin'),
            dict(tx='a', action='write', key='k59', value=2581),
            dict(tx='b', action='begin'),
            dict(tx='b', action='read', key='k59'),
            dict(tx='a', action='commit'),
            dict(tx='b', action='read', key='k59'),
        ]
        result = simulate(operations)
        self.assertEqual(result['metrics']['blocked'], 1)
        self.assertEqual(result['events'][-1]['value'], 2581)

    def test_case_2582(self):
        operations = [
            dict(tx='a', action='begin'),
            dict(tx='a', action='write', key='k60', value=2582),
            dict(tx='b', action='begin'),
            dict(tx='b', action='read', key='k60'),
            dict(tx='a', action='rollback'),
            dict(tx='b', action='read', key='k60'),
        ]
        result = simulate(operations)
        self.assertEqual(result['metrics']['blocked'], 1)
        self.assertEqual(result['events'][-1]['value'], None)

    def test_case_2583(self):
        operations = [
            dict(tx='a', action='begin'),
            dict(tx='a', action='write', key='k61', value=2583),
            dict(tx='b', action='begin'),
            dict(tx='b', action='read', key='k61'),
            dict(tx='a', action='commit'),
            dict(tx='b', action='read', key='k61'),
        ]
        result = simulate(operations)
        self.assertEqual(result['metrics']['blocked'], 1)
        self.assertEqual(result['events'][-1]['value'], 2583)

    def test_case_2584(self):
        operations = [
            dict(tx='a', action='begin'),
            dict(tx='a', action='write', key='k62', value=2584),
            dict(tx='b', action='begin'),
            dict(tx='b', action='read', key='k62'),
            dict(tx='a', action='rollback'),
            dict(tx='b', action='read', key='k62'),
        ]
        result = simulate(operations)
        self.assertEqual(result['metrics']['blocked'], 1)
        self.assertEqual(result['events'][-1]['value'], None)

    def test_case_2585(self):
        operations = [
            dict(tx='a', action='begin'),
            dict(tx='a', action='write', key='k63', value=2585),
            dict(tx='b', action='begin'),
            dict(tx='b', action='read', key='k63'),
            dict(tx='a', action='commit'),
            dict(tx='b', action='read', key='k63'),
        ]
        result = simulate(operations)
        self.assertEqual(result['metrics']['blocked'], 1)
        self.assertEqual(result['events'][-1]['value'], 2585)

    def test_case_2586(self):
        operations = [
            dict(tx='a', action='begin'),
            dict(tx='a', action='write', key='k64', value=2586),
            dict(tx='b', action='begin'),
            dict(tx='b', action='read', key='k64'),
            dict(tx='a', action='rollback'),
            dict(tx='b', action='read', key='k64'),
        ]
        result = simulate(operations)
        self.assertEqual(result['metrics']['blocked'], 1)
        self.assertEqual(result['events'][-1]['value'], None)

    def test_case_2587(self):
        operations = [
            dict(tx='a', action='begin'),
            dict(tx='a', action='write', key='k65', value=2587),
            dict(tx='b', action='begin'),
            dict(tx='b', action='read', key='k65'),
            dict(tx='a', action='commit'),
            dict(tx='b', action='read', key='k65'),
        ]
        result = simulate(operations)
        self.assertEqual(result['metrics']['blocked'], 1)
        self.assertEqual(result['events'][-1]['value'], 2587)

    def test_case_2588(self):
        operations = [
            dict(tx='a', action='begin'),
            dict(tx='a', action='write', key='k66', value=2588),
            dict(tx='b', action='begin'),
            dict(tx='b', action='read', key='k66'),
            dict(tx='a', action='rollback'),
            dict(tx='b', action='read', key='k66'),
        ]
        result = simulate(operations)
        self.assertEqual(result['metrics']['blocked'], 1)
        self.assertEqual(result['events'][-1]['value'], None)

    def test_case_2589(self):
        operations = [
            dict(tx='a', action='begin'),
            dict(tx='a', action='write', key='k67', value=2589),
            dict(tx='b', action='begin'),
            dict(tx='b', action='read', key='k67'),
            dict(tx='a', action='commit'),
            dict(tx='b', action='read', key='k67'),
        ]
        result = simulate(operations)
        self.assertEqual(result['metrics']['blocked'], 1)
        self.assertEqual(result['events'][-1]['value'], 2589)

    def test_case_2590(self):
        operations = [
            dict(tx='a', action='begin'),
            dict(tx='a', action='write', key='k68', value=2590),
            dict(tx='b', action='begin'),
            dict(tx='b', action='read', key='k68'),
            dict(tx='a', action='rollback'),
            dict(tx='b', action='read', key='k68'),
        ]
        result = simulate(operations)
        self.assertEqual(result['metrics']['blocked'], 1)
        self.assertEqual(result['events'][-1]['value'], None)

    def test_case_2591(self):
        operations = [
            dict(tx='a', action='begin'),
            dict(tx='a', action='write', key='k69', value=2591),
            dict(tx='b', action='begin'),
            dict(tx='b', action='read', key='k69'),
            dict(tx='a', action='commit'),
            dict(tx='b', action='read', key='k69'),
        ]
        result = simulate(operations)
        self.assertEqual(result['metrics']['blocked'], 1)
        self.assertEqual(result['events'][-1]['value'], 2591)

    def test_case_2592(self):
        operations = [
            dict(tx='a', action='begin'),
            dict(tx='a', action='write', key='k70', value=2592),
            dict(tx='b', action='begin'),
            dict(tx='b', action='read', key='k70'),
            dict(tx='a', action='rollback'),
            dict(tx='b', action='read', key='k70'),
        ]
        result = simulate(operations)
        self.assertEqual(result['metrics']['blocked'], 1)
        self.assertEqual(result['events'][-1]['value'], None)

    def test_case_2593(self):
        operations = [
            dict(tx='a', action='begin'),
            dict(tx='a', action='write', key='k71', value=2593),
            dict(tx='b', action='begin'),
            dict(tx='b', action='read', key='k71'),
            dict(tx='a', action='commit'),
            dict(tx='b', action='read', key='k71'),
        ]
        result = simulate(operations)
        self.assertEqual(result['metrics']['blocked'], 1)
        self.assertEqual(result['events'][-1]['value'], 2593)

    def test_case_2594(self):
        operations = [
            dict(tx='a', action='begin'),
            dict(tx='a', action='write', key='k72', value=2594),
            dict(tx='b', action='begin'),
            dict(tx='b', action='read', key='k72'),
            dict(tx='a', action='rollback'),
            dict(tx='b', action='read', key='k72'),
        ]
        result = simulate(operations)
        self.assertEqual(result['metrics']['blocked'], 1)
        self.assertEqual(result['events'][-1]['value'], None)

    def test_case_2595(self):
        operations = [
            dict(tx='a', action='begin'),
            dict(tx='a', action='write', key='k73', value=2595),
            dict(tx='b', action='begin'),
            dict(tx='b', action='read', key='k73'),
            dict(tx='a', action='commit'),
            dict(tx='b', action='read', key='k73'),
        ]
        result = simulate(operations)
        self.assertEqual(result['metrics']['blocked'], 1)
        self.assertEqual(result['events'][-1]['value'], 2595)

    def test_case_2596(self):
        operations = [
            dict(tx='a', action='begin'),
            dict(tx='a', action='write', key='k74', value=2596),
            dict(tx='b', action='begin'),
            dict(tx='b', action='read', key='k74'),
            dict(tx='a', action='rollback'),
            dict(tx='b', action='read', key='k74'),
        ]
        result = simulate(operations)
        self.assertEqual(result['metrics']['blocked'], 1)
        self.assertEqual(result['events'][-1]['value'], None)

    def test_case_2597(self):
        operations = [
            dict(tx='a', action='begin'),
            dict(tx='a', action='write', key='k75', value=2597),
            dict(tx='b', action='begin'),
            dict(tx='b', action='read', key='k75'),
            dict(tx='a', action='commit'),
            dict(tx='b', action='read', key='k75'),
        ]
        result = simulate(operations)
        self.assertEqual(result['metrics']['blocked'], 1)
        self.assertEqual(result['events'][-1]['value'], 2597)

    def test_case_2598(self):
        operations = [
            dict(tx='a', action='begin'),
            dict(tx='a', action='write', key='k76', value=2598),
            dict(tx='b', action='begin'),
            dict(tx='b', action='read', key='k76'),
            dict(tx='a', action='rollback'),
            dict(tx='b', action='read', key='k76'),
        ]
        result = simulate(operations)
        self.assertEqual(result['metrics']['blocked'], 1)
        self.assertEqual(result['events'][-1]['value'], None)

    def test_case_2599(self):
        operations = [
            dict(tx='a', action='begin'),
            dict(tx='a', action='write', key='k77', value=2599),
            dict(tx='b', action='begin'),
            dict(tx='b', action='read', key='k77'),
            dict(tx='a', action='commit'),
            dict(tx='b', action='read', key='k77'),
        ]
        result = simulate(operations)
        self.assertEqual(result['metrics']['blocked'], 1)
        self.assertEqual(result['events'][-1]['value'], 2599)

