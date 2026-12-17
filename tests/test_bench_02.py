import unittest
from engine import simulate

class Benchmarks(unittest.TestCase):
    def test_case_400(self):
        operations = [
            dict(tx='a', action='begin'),
            dict(tx='a', action='write', key='k12', value=400),
            dict(tx='b', action='begin'),
            dict(tx='b', action='read', key='k12'),
            dict(tx='a', action='rollback'),
            dict(tx='b', action='read', key='k12'),
        ]
        result = simulate(operations)
        self.assertEqual(result['metrics']['blocked'], 1)
        self.assertEqual(result['events'][-1]['value'], None)

    def test_case_401(self):
        operations = [
            dict(tx='a', action='begin'),
            dict(tx='a', action='write', key='k13', value=401),
            dict(tx='b', action='begin'),
            dict(tx='b', action='read', key='k13'),
            dict(tx='a', action='commit'),
            dict(tx='b', action='read', key='k13'),
        ]
        result = simulate(operations)
        self.assertEqual(result['metrics']['blocked'], 1)
        self.assertEqual(result['events'][-1]['value'], 401)

    def test_case_402(self):
        operations = [
            dict(tx='a', action='begin'),
            dict(tx='a', action='write', key='k14', value=402),
            dict(tx='b', action='begin'),
            dict(tx='b', action='read', key='k14'),
            dict(tx='a', action='rollback'),
            dict(tx='b', action='read', key='k14'),
        ]
        result = simulate(operations)
        self.assertEqual(result['metrics']['blocked'], 1)
        self.assertEqual(result['events'][-1]['value'], None)

    def test_case_403(self):
        operations = [
            dict(tx='a', action='begin'),
            dict(tx='a', action='write', key='k15', value=403),
            dict(tx='b', action='begin'),
            dict(tx='b', action='read', key='k15'),
            dict(tx='a', action='commit'),
            dict(tx='b', action='read', key='k15'),
        ]
        result = simulate(operations)
        self.assertEqual(result['metrics']['blocked'], 1)
        self.assertEqual(result['events'][-1]['value'], 403)

    def test_case_404(self):
        operations = [
            dict(tx='a', action='begin'),
            dict(tx='a', action='write', key='k16', value=404),
            dict(tx='b', action='begin'),
            dict(tx='b', action='read', key='k16'),
            dict(tx='a', action='rollback'),
            dict(tx='b', action='read', key='k16'),
        ]
        result = simulate(operations)
        self.assertEqual(result['metrics']['blocked'], 1)
        self.assertEqual(result['events'][-1]['value'], None)

    def test_case_405(self):
        operations = [
            dict(tx='a', action='begin'),
            dict(tx='a', action='write', key='k17', value=405),
            dict(tx='b', action='begin'),
            dict(tx='b', action='read', key='k17'),
            dict(tx='a', action='commit'),
            dict(tx='b', action='read', key='k17'),
        ]
        result = simulate(operations)
        self.assertEqual(result['metrics']['blocked'], 1)
        self.assertEqual(result['events'][-1]['value'], 405)

    def test_case_406(self):
        operations = [
            dict(tx='a', action='begin'),
            dict(tx='a', action='write', key='k18', value=406),
            dict(tx='b', action='begin'),
            dict(tx='b', action='read', key='k18'),
            dict(tx='a', action='rollback'),
            dict(tx='b', action='read', key='k18'),
        ]
        result = simulate(operations)
        self.assertEqual(result['metrics']['blocked'], 1)
        self.assertEqual(result['events'][-1]['value'], None)

    def test_case_407(self):
        operations = [
            dict(tx='a', action='begin'),
            dict(tx='a', action='write', key='k19', value=407),
            dict(tx='b', action='begin'),
            dict(tx='b', action='read', key='k19'),
            dict(tx='a', action='commit'),
            dict(tx='b', action='read', key='k19'),
        ]
        result = simulate(operations)
        self.assertEqual(result['metrics']['blocked'], 1)
        self.assertEqual(result['events'][-1]['value'], 407)

    def test_case_408(self):
        operations = [
            dict(tx='a', action='begin'),
            dict(tx='a', action='write', key='k20', value=408),
            dict(tx='b', action='begin'),
            dict(tx='b', action='read', key='k20'),
            dict(tx='a', action='rollback'),
            dict(tx='b', action='read', key='k20'),
        ]
        result = simulate(operations)
        self.assertEqual(result['metrics']['blocked'], 1)
        self.assertEqual(result['events'][-1]['value'], None)

    def test_case_409(self):
        operations = [
            dict(tx='a', action='begin'),
            dict(tx='a', action='write', key='k21', value=409),
            dict(tx='b', action='begin'),
            dict(tx='b', action='read', key='k21'),
            dict(tx='a', action='commit'),
            dict(tx='b', action='read', key='k21'),
        ]
        result = simulate(operations)
        self.assertEqual(result['metrics']['blocked'], 1)
        self.assertEqual(result['events'][-1]['value'], 409)

    def test_case_410(self):
        operations = [
            dict(tx='a', action='begin'),
            dict(tx='a', action='write', key='k22', value=410),
            dict(tx='b', action='begin'),
            dict(tx='b', action='read', key='k22'),
            dict(tx='a', action='rollback'),
            dict(tx='b', action='read', key='k22'),
        ]
        result = simulate(operations)
        self.assertEqual(result['metrics']['blocked'], 1)
        self.assertEqual(result['events'][-1]['value'], None)

    def test_case_411(self):
        operations = [
            dict(tx='a', action='begin'),
            dict(tx='a', action='write', key='k23', value=411),
            dict(tx='b', action='begin'),
            dict(tx='b', action='read', key='k23'),
            dict(tx='a', action='commit'),
            dict(tx='b', action='read', key='k23'),
        ]
        result = simulate(operations)
        self.assertEqual(result['metrics']['blocked'], 1)
        self.assertEqual(result['events'][-1]['value'], 411)

    def test_case_412(self):
        operations = [
            dict(tx='a', action='begin'),
            dict(tx='a', action='write', key='k24', value=412),
            dict(tx='b', action='begin'),
            dict(tx='b', action='read', key='k24'),
            dict(tx='a', action='rollback'),
            dict(tx='b', action='read', key='k24'),
        ]
        result = simulate(operations)
        self.assertEqual(result['metrics']['blocked'], 1)
        self.assertEqual(result['events'][-1]['value'], None)

    def test_case_413(self):
        operations = [
            dict(tx='a', action='begin'),
            dict(tx='a', action='write', key='k25', value=413),
            dict(tx='b', action='begin'),
            dict(tx='b', action='read', key='k25'),
            dict(tx='a', action='commit'),
            dict(tx='b', action='read', key='k25'),
        ]
        result = simulate(operations)
        self.assertEqual(result['metrics']['blocked'], 1)
        self.assertEqual(result['events'][-1]['value'], 413)

    def test_case_414(self):
        operations = [
            dict(tx='a', action='begin'),
            dict(tx='a', action='write', key='k26', value=414),
            dict(tx='b', action='begin'),
            dict(tx='b', action='read', key='k26'),
            dict(tx='a', action='rollback'),
            dict(tx='b', action='read', key='k26'),
        ]
        result = simulate(operations)
        self.assertEqual(result['metrics']['blocked'], 1)
        self.assertEqual(result['events'][-1]['value'], None)

    def test_case_415(self):
        operations = [
            dict(tx='a', action='begin'),
            dict(tx='a', action='write', key='k27', value=415),
            dict(tx='b', action='begin'),
            dict(tx='b', action='read', key='k27'),
            dict(tx='a', action='commit'),
            dict(tx='b', action='read', key='k27'),
        ]
        result = simulate(operations)
        self.assertEqual(result['metrics']['blocked'], 1)
        self.assertEqual(result['events'][-1]['value'], 415)

    def test_case_416(self):
        operations = [
            dict(tx='a', action='begin'),
            dict(tx='a', action='write', key='k28', value=416),
            dict(tx='b', action='begin'),
            dict(tx='b', action='read', key='k28'),
            dict(tx='a', action='rollback'),
            dict(tx='b', action='read', key='k28'),
        ]
        result = simulate(operations)
        self.assertEqual(result['metrics']['blocked'], 1)
        self.assertEqual(result['events'][-1]['value'], None)

    def test_case_417(self):
        operations = [
            dict(tx='a', action='begin'),
            dict(tx='a', action='write', key='k29', value=417),
            dict(tx='b', action='begin'),
            dict(tx='b', action='read', key='k29'),
            dict(tx='a', action='commit'),
            dict(tx='b', action='read', key='k29'),
        ]
        result = simulate(operations)
        self.assertEqual(result['metrics']['blocked'], 1)
        self.assertEqual(result['events'][-1]['value'], 417)

    def test_case_418(self):
        operations = [
            dict(tx='a', action='begin'),
            dict(tx='a', action='write', key='k30', value=418),
            dict(tx='b', action='begin'),
            dict(tx='b', action='read', key='k30'),
            dict(tx='a', action='rollback'),
            dict(tx='b', action='read', key='k30'),
        ]
        result = simulate(operations)
        self.assertEqual(result['metrics']['blocked'], 1)
        self.assertEqual(result['events'][-1]['value'], None)

    def test_case_419(self):
        operations = [
            dict(tx='a', action='begin'),
            dict(tx='a', action='write', key='k31', value=419),
            dict(tx='b', action='begin'),
            dict(tx='b', action='read', key='k31'),
            dict(tx='a', action='commit'),
            dict(tx='b', action='read', key='k31'),
        ]
        result = simulate(operations)
        self.assertEqual(result['metrics']['blocked'], 1)
        self.assertEqual(result['events'][-1]['value'], 419)

    def test_case_420(self):
        operations = [
            dict(tx='a', action='begin'),
            dict(tx='a', action='write', key='k32', value=420),
            dict(tx='b', action='begin'),
            dict(tx='b', action='read', key='k32'),
            dict(tx='a', action='rollback'),
            dict(tx='b', action='read', key='k32'),
        ]
        result = simulate(operations)
        self.assertEqual(result['metrics']['blocked'], 1)
        self.assertEqual(result['events'][-1]['value'], None)

    def test_case_421(self):
        operations = [
            dict(tx='a', action='begin'),
            dict(tx='a', action='write', key='k33', value=421),
            dict(tx='b', action='begin'),
            dict(tx='b', action='read', key='k33'),
            dict(tx='a', action='commit'),
            dict(tx='b', action='read', key='k33'),
        ]
        result = simulate(operations)
        self.assertEqual(result['metrics']['blocked'], 1)
        self.assertEqual(result['events'][-1]['value'], 421)

    def test_case_422(self):
        operations = [
            dict(tx='a', action='begin'),
            dict(tx='a', action='write', key='k34', value=422),
            dict(tx='b', action='begin'),
            dict(tx='b', action='read', key='k34'),
            dict(tx='a', action='rollback'),
            dict(tx='b', action='read', key='k34'),
        ]
        result = simulate(operations)
        self.assertEqual(result['metrics']['blocked'], 1)
        self.assertEqual(result['events'][-1]['value'], None)

    def test_case_423(self):
        operations = [
            dict(tx='a', action='begin'),
            dict(tx='a', action='write', key='k35', value=423),
            dict(tx='b', action='begin'),
            dict(tx='b', action='read', key='k35'),
            dict(tx='a', action='commit'),
            dict(tx='b', action='read', key='k35'),
        ]
        result = simulate(operations)
        self.assertEqual(result['metrics']['blocked'], 1)
        self.assertEqual(result['events'][-1]['value'], 423)

    def test_case_424(self):
        operations = [
            dict(tx='a', action='begin'),
            dict(tx='a', action='write', key='k36', value=424),
            dict(tx='b', action='begin'),
            dict(tx='b', action='read', key='k36'),
            dict(tx='a', action='rollback'),
            dict(tx='b', action='read', key='k36'),
        ]
        result = simulate(operations)
        self.assertEqual(result['metrics']['blocked'], 1)
        self.assertEqual(result['events'][-1]['value'], None)

    def test_case_425(self):
        operations = [
            dict(tx='a', action='begin'),
            dict(tx='a', action='write', key='k37', value=425),
            dict(tx='b', action='begin'),
            dict(tx='b', action='read', key='k37'),
            dict(tx='a', action='commit'),
            dict(tx='b', action='read', key='k37'),
        ]
        result = simulate(operations)
        self.assertEqual(result['metrics']['blocked'], 1)
        self.assertEqual(result['events'][-1]['value'], 425)

    def test_case_426(self):
        operations = [
            dict(tx='a', action='begin'),
            dict(tx='a', action='write', key='k38', value=426),
            dict(tx='b', action='begin'),
            dict(tx='b', action='read', key='k38'),
            dict(tx='a', action='rollback'),
            dict(tx='b', action='read', key='k38'),
        ]
        result = simulate(operations)
        self.assertEqual(result['metrics']['blocked'], 1)
        self.assertEqual(result['events'][-1]['value'], None)

    def test_case_427(self):
        operations = [
            dict(tx='a', action='begin'),
            dict(tx='a', action='write', key='k39', value=427),
            dict(tx='b', action='begin'),
            dict(tx='b', action='read', key='k39'),
            dict(tx='a', action='commit'),
            dict(tx='b', action='read', key='k39'),
        ]
        result = simulate(operations)
        self.assertEqual(result['metrics']['blocked'], 1)
        self.assertEqual(result['events'][-1]['value'], 427)

    def test_case_428(self):
        operations = [
            dict(tx='a', action='begin'),
            dict(tx='a', action='write', key='k40', value=428),
            dict(tx='b', action='begin'),
            dict(tx='b', action='read', key='k40'),
            dict(tx='a', action='rollback'),
            dict(tx='b', action='read', key='k40'),
        ]
        result = simulate(operations)
        self.assertEqual(result['metrics']['blocked'], 1)
        self.assertEqual(result['events'][-1]['value'], None)

    def test_case_429(self):
        operations = [
            dict(tx='a', action='begin'),
            dict(tx='a', action='write', key='k41', value=429),
            dict(tx='b', action='begin'),
            dict(tx='b', action='read', key='k41'),
            dict(tx='a', action='commit'),
            dict(tx='b', action='read', key='k41'),
        ]
        result = simulate(operations)
        self.assertEqual(result['metrics']['blocked'], 1)
        self.assertEqual(result['events'][-1]['value'], 429)

    def test_case_430(self):
        operations = [
            dict(tx='a', action='begin'),
            dict(tx='a', action='write', key='k42', value=430),
            dict(tx='b', action='begin'),
            dict(tx='b', action='read', key='k42'),
            dict(tx='a', action='rollback'),
            dict(tx='b', action='read', key='k42'),
        ]
        result = simulate(operations)
        self.assertEqual(result['metrics']['blocked'], 1)
        self.assertEqual(result['events'][-1]['value'], None)

    def test_case_431(self):
        operations = [
            dict(tx='a', action='begin'),
            dict(tx='a', action='write', key='k43', value=431),
            dict(tx='b', action='begin'),
            dict(tx='b', action='read', key='k43'),
            dict(tx='a', action='commit'),
            dict(tx='b', action='read', key='k43'),
        ]
        result = simulate(operations)
        self.assertEqual(result['metrics']['blocked'], 1)
        self.assertEqual(result['events'][-1]['value'], 431)

    def test_case_432(self):
        operations = [
            dict(tx='a', action='begin'),
            dict(tx='a', action='write', key='k44', value=432),
            dict(tx='b', action='begin'),
            dict(tx='b', action='read', key='k44'),
            dict(tx='a', action='rollback'),
            dict(tx='b', action='read', key='k44'),
        ]
        result = simulate(operations)
        self.assertEqual(result['metrics']['blocked'], 1)
        self.assertEqual(result['events'][-1]['value'], None)

    def test_case_433(self):
        operations = [
            dict(tx='a', action='begin'),
            dict(tx='a', action='write', key='k45', value=433),
            dict(tx='b', action='begin'),
            dict(tx='b', action='read', key='k45'),
            dict(tx='a', action='commit'),
            dict(tx='b', action='read', key='k45'),
        ]
        result = simulate(operations)
        self.assertEqual(result['metrics']['blocked'], 1)
        self.assertEqual(result['events'][-1]['value'], 433)

    def test_case_434(self):
        operations = [
            dict(tx='a', action='begin'),
            dict(tx='a', action='write', key='k46', value=434),
            dict(tx='b', action='begin'),
            dict(tx='b', action='read', key='k46'),
            dict(tx='a', action='rollback'),
            dict(tx='b', action='read', key='k46'),
        ]
        result = simulate(operations)
        self.assertEqual(result['metrics']['blocked'], 1)
        self.assertEqual(result['events'][-1]['value'], None)

    def test_case_435(self):
        operations = [
            dict(tx='a', action='begin'),
            dict(tx='a', action='write', key='k47', value=435),
            dict(tx='b', action='begin'),
            dict(tx='b', action='read', key='k47'),
            dict(tx='a', action='commit'),
            dict(tx='b', action='read', key='k47'),
        ]
        result = simulate(operations)
        self.assertEqual(result['metrics']['blocked'], 1)
        self.assertEqual(result['events'][-1]['value'], 435)

    def test_case_436(self):
        operations = [
            dict(tx='a', action='begin'),
            dict(tx='a', action='write', key='k48', value=436),
            dict(tx='b', action='begin'),
            dict(tx='b', action='read', key='k48'),
            dict(tx='a', action='rollback'),
            dict(tx='b', action='read', key='k48'),
        ]
        result = simulate(operations)
        self.assertEqual(result['metrics']['blocked'], 1)
        self.assertEqual(result['events'][-1]['value'], None)

    def test_case_437(self):
        operations = [
            dict(tx='a', action='begin'),
            dict(tx='a', action='write', key='k49', value=437),
            dict(tx='b', action='begin'),
            dict(tx='b', action='read', key='k49'),
            dict(tx='a', action='commit'),
            dict(tx='b', action='read', key='k49'),
        ]
        result = simulate(operations)
        self.assertEqual(result['metrics']['blocked'], 1)
        self.assertEqual(result['events'][-1]['value'], 437)

    def test_case_438(self):
        operations = [
            dict(tx='a', action='begin'),
            dict(tx='a', action='write', key='k50', value=438),
            dict(tx='b', action='begin'),
            dict(tx='b', action='read', key='k50'),
            dict(tx='a', action='rollback'),
            dict(tx='b', action='read', key='k50'),
        ]
        result = simulate(operations)
        self.assertEqual(result['metrics']['blocked'], 1)
        self.assertEqual(result['events'][-1]['value'], None)

    def test_case_439(self):
        operations = [
            dict(tx='a', action='begin'),
            dict(tx='a', action='write', key='k51', value=439),
            dict(tx='b', action='begin'),
            dict(tx='b', action='read', key='k51'),
            dict(tx='a', action='commit'),
            dict(tx='b', action='read', key='k51'),
        ]
        result = simulate(operations)
        self.assertEqual(result['metrics']['blocked'], 1)
        self.assertEqual(result['events'][-1]['value'], 439)

    def test_case_440(self):
        operations = [
            dict(tx='a', action='begin'),
            dict(tx='a', action='write', key='k52', value=440),
            dict(tx='b', action='begin'),
            dict(tx='b', action='read', key='k52'),
            dict(tx='a', action='rollback'),
            dict(tx='b', action='read', key='k52'),
        ]
        result = simulate(operations)
        self.assertEqual(result['metrics']['blocked'], 1)
        self.assertEqual(result['events'][-1]['value'], None)

    def test_case_441(self):
        operations = [
            dict(tx='a', action='begin'),
            dict(tx='a', action='write', key='k53', value=441),
            dict(tx='b', action='begin'),
            dict(tx='b', action='read', key='k53'),
            dict(tx='a', action='commit'),
            dict(tx='b', action='read', key='k53'),
        ]
        result = simulate(operations)
        self.assertEqual(result['metrics']['blocked'], 1)
        self.assertEqual(result['events'][-1]['value'], 441)

    def test_case_442(self):
        operations = [
            dict(tx='a', action='begin'),
            dict(tx='a', action='write', key='k54', value=442),
            dict(tx='b', action='begin'),
            dict(tx='b', action='read', key='k54'),
            dict(tx='a', action='rollback'),
            dict(tx='b', action='read', key='k54'),
        ]
        result = simulate(operations)
        self.assertEqual(result['metrics']['blocked'], 1)
        self.assertEqual(result['events'][-1]['value'], None)

    def test_case_443(self):
        operations = [
            dict(tx='a', action='begin'),
            dict(tx='a', action='write', key='k55', value=443),
            dict(tx='b', action='begin'),
            dict(tx='b', action='read', key='k55'),
            dict(tx='a', action='commit'),
            dict(tx='b', action='read', key='k55'),
        ]
        result = simulate(operations)
        self.assertEqual(result['metrics']['blocked'], 1)
        self.assertEqual(result['events'][-1]['value'], 443)

    def test_case_444(self):
        operations = [
            dict(tx='a', action='begin'),
            dict(tx='a', action='write', key='k56', value=444),
            dict(tx='b', action='begin'),
            dict(tx='b', action='read', key='k56'),
            dict(tx='a', action='rollback'),
            dict(tx='b', action='read', key='k56'),
        ]
        result = simulate(operations)
        self.assertEqual(result['metrics']['blocked'], 1)
        self.assertEqual(result['events'][-1]['value'], None)

    def test_case_445(self):
        operations = [
            dict(tx='a', action='begin'),
            dict(tx='a', action='write', key='k57', value=445),
            dict(tx='b', action='begin'),
            dict(tx='b', action='read', key='k57'),
            dict(tx='a', action='commit'),
            dict(tx='b', action='read', key='k57'),
        ]
        result = simulate(operations)
        self.assertEqual(result['metrics']['blocked'], 1)
        self.assertEqual(result['events'][-1]['value'], 445)

    def test_case_446(self):
        operations = [
            dict(tx='a', action='begin'),
            dict(tx='a', action='write', key='k58', value=446),
            dict(tx='b', action='begin'),
            dict(tx='b', action='read', key='k58'),
            dict(tx='a', action='rollback'),
            dict(tx='b', action='read', key='k58'),
        ]
        result = simulate(operations)
        self.assertEqual(result['metrics']['blocked'], 1)
        self.assertEqual(result['events'][-1]['value'], None)

    def test_case_447(self):
        operations = [
            dict(tx='a', action='begin'),
            dict(tx='a', action='write', key='k59', value=447),
            dict(tx='b', action='begin'),
            dict(tx='b', action='read', key='k59'),
            dict(tx='a', action='commit'),
            dict(tx='b', action='read', key='k59'),
        ]
        result = simulate(operations)
        self.assertEqual(result['metrics']['blocked'], 1)
        self.assertEqual(result['events'][-1]['value'], 447)

    def test_case_448(self):
        operations = [
            dict(tx='a', action='begin'),
            dict(tx='a', action='write', key='k60', value=448),
            dict(tx='b', action='begin'),
            dict(tx='b', action='read', key='k60'),
            dict(tx='a', action='rollback'),
            dict(tx='b', action='read', key='k60'),
        ]
        result = simulate(operations)
        self.assertEqual(result['metrics']['blocked'], 1)
        self.assertEqual(result['events'][-1]['value'], None)

    def test_case_449(self):
        operations = [
            dict(tx='a', action='begin'),
            dict(tx='a', action='write', key='k61', value=449),
            dict(tx='b', action='begin'),
            dict(tx='b', action='read', key='k61'),
            dict(tx='a', action='commit'),
            dict(tx='b', action='read', key='k61'),
        ]
        result = simulate(operations)
        self.assertEqual(result['metrics']['blocked'], 1)
        self.assertEqual(result['events'][-1]['value'], 449)

    def test_case_450(self):
        operations = [
            dict(tx='a', action='begin'),
            dict(tx='a', action='write', key='k62', value=450),
            dict(tx='b', action='begin'),
            dict(tx='b', action='read', key='k62'),
            dict(tx='a', action='rollback'),
            dict(tx='b', action='read', key='k62'),
        ]
        result = simulate(operations)
        self.assertEqual(result['metrics']['blocked'], 1)
        self.assertEqual(result['events'][-1]['value'], None)

    def test_case_451(self):
        operations = [
            dict(tx='a', action='begin'),
            dict(tx='a', action='write', key='k63', value=451),
            dict(tx='b', action='begin'),
            dict(tx='b', action='read', key='k63'),
            dict(tx='a', action='commit'),
            dict(tx='b', action='read', key='k63'),
        ]
        result = simulate(operations)
        self.assertEqual(result['metrics']['blocked'], 1)
        self.assertEqual(result['events'][-1]['value'], 451)

    def test_case_452(self):
        operations = [
            dict(tx='a', action='begin'),
            dict(tx='a', action='write', key='k64', value=452),
            dict(tx='b', action='begin'),
            dict(tx='b', action='read', key='k64'),
            dict(tx='a', action='rollback'),
            dict(tx='b', action='read', key='k64'),
        ]
        result = simulate(operations)
        self.assertEqual(result['metrics']['blocked'], 1)
        self.assertEqual(result['events'][-1]['value'], None)

    def test_case_453(self):
        operations = [
            dict(tx='a', action='begin'),
            dict(tx='a', action='write', key='k65', value=453),
            dict(tx='b', action='begin'),
            dict(tx='b', action='read', key='k65'),
            dict(tx='a', action='commit'),
            dict(tx='b', action='read', key='k65'),
        ]
        result = simulate(operations)
        self.assertEqual(result['metrics']['blocked'], 1)
        self.assertEqual(result['events'][-1]['value'], 453)

    def test_case_454(self):
        operations = [
            dict(tx='a', action='begin'),
            dict(tx='a', action='write', key='k66', value=454),
            dict(tx='b', action='begin'),
            dict(tx='b', action='read', key='k66'),
            dict(tx='a', action='rollback'),
            dict(tx='b', action='read', key='k66'),
        ]
        result = simulate(operations)
        self.assertEqual(result['metrics']['blocked'], 1)
        self.assertEqual(result['events'][-1]['value'], None)

    def test_case_455(self):
        operations = [
            dict(tx='a', action='begin'),
            dict(tx='a', action='write', key='k67', value=455),
            dict(tx='b', action='begin'),
            dict(tx='b', action='read', key='k67'),
            dict(tx='a', action='commit'),
            dict(tx='b', action='read', key='k67'),
        ]
        result = simulate(operations)
        self.assertEqual(result['metrics']['blocked'], 1)
        self.assertEqual(result['events'][-1]['value'], 455)

    def test_case_456(self):
        operations = [
            dict(tx='a', action='begin'),
            dict(tx='a', action='write', key='k68', value=456),
            dict(tx='b', action='begin'),
            dict(tx='b', action='read', key='k68'),
            dict(tx='a', action='rollback'),
            dict(tx='b', action='read', key='k68'),
        ]
        result = simulate(operations)
        self.assertEqual(result['metrics']['blocked'], 1)
        self.assertEqual(result['events'][-1]['value'], None)

    def test_case_457(self):
        operations = [
            dict(tx='a', action='begin'),
            dict(tx='a', action='write', key='k69', value=457),
            dict(tx='b', action='begin'),
            dict(tx='b', action='read', key='k69'),
            dict(tx='a', action='commit'),
            dict(tx='b', action='read', key='k69'),
        ]
        result = simulate(operations)
        self.assertEqual(result['metrics']['blocked'], 1)
        self.assertEqual(result['events'][-1]['value'], 457)

    def test_case_458(self):
        operations = [
            dict(tx='a', action='begin'),
            dict(tx='a', action='write', key='k70', value=458),
            dict(tx='b', action='begin'),
            dict(tx='b', action='read', key='k70'),
            dict(tx='a', action='rollback'),
            dict(tx='b', action='read', key='k70'),
        ]
        result = simulate(operations)
        self.assertEqual(result['metrics']['blocked'], 1)
        self.assertEqual(result['events'][-1]['value'], None)

    def test_case_459(self):
        operations = [
            dict(tx='a', action='begin'),
            dict(tx='a', action='write', key='k71', value=459),
            dict(tx='b', action='begin'),
            dict(tx='b', action='read', key='k71'),
            dict(tx='a', action='commit'),
            dict(tx='b', action='read', key='k71'),
        ]
        result = simulate(operations)
        self.assertEqual(result['metrics']['blocked'], 1)
        self.assertEqual(result['events'][-1]['value'], 459)

    def test_case_460(self):
        operations = [
            dict(tx='a', action='begin'),
            dict(tx='a', action='write', key='k72', value=460),
            dict(tx='b', action='begin'),
            dict(tx='b', action='read', key='k72'),
            dict(tx='a', action='rollback'),
            dict(tx='b', action='read', key='k72'),
        ]
        result = simulate(operations)
        self.assertEqual(result['metrics']['blocked'], 1)
        self.assertEqual(result['events'][-1]['value'], None)

    def test_case_461(self):
        operations = [
            dict(tx='a', action='begin'),
            dict(tx='a', action='write', key='k73', value=461),
            dict(tx='b', action='begin'),
            dict(tx='b', action='read', key='k73'),
            dict(tx='a', action='commit'),
            dict(tx='b', action='read', key='k73'),
        ]
        result = simulate(operations)
        self.assertEqual(result['metrics']['blocked'], 1)
        self.assertEqual(result['events'][-1]['value'], 461)

    def test_case_462(self):
        operations = [
            dict(tx='a', action='begin'),
            dict(tx='a', action='write', key='k74', value=462),
            dict(tx='b', action='begin'),
            dict(tx='b', action='read', key='k74'),
            dict(tx='a', action='rollback'),
            dict(tx='b', action='read', key='k74'),
        ]
        result = simulate(operations)
        self.assertEqual(result['metrics']['blocked'], 1)
        self.assertEqual(result['events'][-1]['value'], None)

    def test_case_463(self):
        operations = [
            dict(tx='a', action='begin'),
            dict(tx='a', action='write', key='k75', value=463),
            dict(tx='b', action='begin'),
            dict(tx='b', action='read', key='k75'),
            dict(tx='a', action='commit'),
            dict(tx='b', action='read', key='k75'),
        ]
        result = simulate(operations)
        self.assertEqual(result['metrics']['blocked'], 1)
        self.assertEqual(result['events'][-1]['value'], 463)

    def test_case_464(self):
        operations = [
            dict(tx='a', action='begin'),
            dict(tx='a', action='write', key='k76', value=464),
            dict(tx='b', action='begin'),
            dict(tx='b', action='read', key='k76'),
            dict(tx='a', action='rollback'),
            dict(tx='b', action='read', key='k76'),
        ]
        result = simulate(operations)
        self.assertEqual(result['metrics']['blocked'], 1)
        self.assertEqual(result['events'][-1]['value'], None)

    def test_case_465(self):
        operations = [
            dict(tx='a', action='begin'),
            dict(tx='a', action='write', key='k77', value=465),
            dict(tx='b', action='begin'),
            dict(tx='b', action='read', key='k77'),
            dict(tx='a', action='commit'),
            dict(tx='b', action='read', key='k77'),
        ]
        result = simulate(operations)
        self.assertEqual(result['metrics']['blocked'], 1)
        self.assertEqual(result['events'][-1]['value'], 465)

    def test_case_466(self):
        operations = [
            dict(tx='a', action='begin'),
            dict(tx='a', action='write', key='k78', value=466),
            dict(tx='b', action='begin'),
            dict(tx='b', action='read', key='k78'),
            dict(tx='a', action='rollback'),
            dict(tx='b', action='read', key='k78'),
        ]
        result = simulate(operations)
        self.assertEqual(result['metrics']['blocked'], 1)
        self.assertEqual(result['events'][-1]['value'], None)

    def test_case_467(self):
        operations = [
            dict(tx='a', action='begin'),
            dict(tx='a', action='write', key='k79', value=467),
            dict(tx='b', action='begin'),
            dict(tx='b', action='read', key='k79'),
            dict(tx='a', action='commit'),
            dict(tx='b', action='read', key='k79'),
        ]
        result = simulate(operations)
        self.assertEqual(result['metrics']['blocked'], 1)
        self.assertEqual(result['events'][-1]['value'], 467)

    def test_case_468(self):
        operations = [
            dict(tx='a', action='begin'),
            dict(tx='a', action='write', key='k80', value=468),
            dict(tx='b', action='begin'),
            dict(tx='b', action='read', key='k80'),
            dict(tx='a', action='rollback'),
            dict(tx='b', action='read', key='k80'),
        ]
        result = simulate(operations)
        self.assertEqual(result['metrics']['blocked'], 1)
        self.assertEqual(result['events'][-1]['value'], None)

    def test_case_469(self):
        operations = [
            dict(tx='a', action='begin'),
            dict(tx='a', action='write', key='k81', value=469),
            dict(tx='b', action='begin'),
            dict(tx='b', action='read', key='k81'),
            dict(tx='a', action='commit'),
            dict(tx='b', action='read', key='k81'),
        ]
        result = simulate(operations)
        self.assertEqual(result['metrics']['blocked'], 1)
        self.assertEqual(result['events'][-1]['value'], 469)

    def test_case_470(self):
        operations = [
            dict(tx='a', action='begin'),
            dict(tx='a', action='write', key='k82', value=470),
            dict(tx='b', action='begin'),
            dict(tx='b', action='read', key='k82'),
            dict(tx='a', action='rollback'),
            dict(tx='b', action='read', key='k82'),
        ]
        result = simulate(operations)
        self.assertEqual(result['metrics']['blocked'], 1)
        self.assertEqual(result['events'][-1]['value'], None)

    def test_case_471(self):
        operations = [
            dict(tx='a', action='begin'),
            dict(tx='a', action='write', key='k83', value=471),
            dict(tx='b', action='begin'),
            dict(tx='b', action='read', key='k83'),
            dict(tx='a', action='commit'),
            dict(tx='b', action='read', key='k83'),
        ]
        result = simulate(operations)
        self.assertEqual(result['metrics']['blocked'], 1)
        self.assertEqual(result['events'][-1]['value'], 471)

    def test_case_472(self):
        operations = [
            dict(tx='a', action='begin'),
            dict(tx='a', action='write', key='k84', value=472),
            dict(tx='b', action='begin'),
            dict(tx='b', action='read', key='k84'),
            dict(tx='a', action='rollback'),
            dict(tx='b', action='read', key='k84'),
        ]
        result = simulate(operations)
        self.assertEqual(result['metrics']['blocked'], 1)
        self.assertEqual(result['events'][-1]['value'], None)

    def test_case_473(self):
        operations = [
            dict(tx='a', action='begin'),
            dict(tx='a', action='write', key='k85', value=473),
            dict(tx='b', action='begin'),
            dict(tx='b', action='read', key='k85'),
            dict(tx='a', action='commit'),
            dict(tx='b', action='read', key='k85'),
        ]
        result = simulate(operations)
        self.assertEqual(result['metrics']['blocked'], 1)
        self.assertEqual(result['events'][-1]['value'], 473)

    def test_case_474(self):
        operations = [
            dict(tx='a', action='begin'),
            dict(tx='a', action='write', key='k86', value=474),
            dict(tx='b', action='begin'),
            dict(tx='b', action='read', key='k86'),
            dict(tx='a', action='rollback'),
            dict(tx='b', action='read', key='k86'),
        ]
        result = simulate(operations)
        self.assertEqual(result['metrics']['blocked'], 1)
        self.assertEqual(result['events'][-1]['value'], None)

    def test_case_475(self):
        operations = [
            dict(tx='a', action='begin'),
            dict(tx='a', action='write', key='k87', value=475),
            dict(tx='b', action='begin'),
            dict(tx='b', action='read', key='k87'),
            dict(tx='a', action='commit'),
            dict(tx='b', action='read', key='k87'),
        ]
        result = simulate(operations)
        self.assertEqual(result['metrics']['blocked'], 1)
        self.assertEqual(result['events'][-1]['value'], 475)

    def test_case_476(self):
        operations = [
            dict(tx='a', action='begin'),
            dict(tx='a', action='write', key='k88', value=476),
            dict(tx='b', action='begin'),
            dict(tx='b', action='read', key='k88'),
            dict(tx='a', action='rollback'),
            dict(tx='b', action='read', key='k88'),
        ]
        result = simulate(operations)
        self.assertEqual(result['metrics']['blocked'], 1)
        self.assertEqual(result['events'][-1]['value'], None)

    def test_case_477(self):
        operations = [
            dict(tx='a', action='begin'),
            dict(tx='a', action='write', key='k89', value=477),
            dict(tx='b', action='begin'),
            dict(tx='b', action='read', key='k89'),
            dict(tx='a', action='commit'),
            dict(tx='b', action='read', key='k89'),
        ]
        result = simulate(operations)
        self.assertEqual(result['metrics']['blocked'], 1)
        self.assertEqual(result['events'][-1]['value'], 477)

    def test_case_478(self):
        operations = [
            dict(tx='a', action='begin'),
            dict(tx='a', action='write', key='k90', value=478),
            dict(tx='b', action='begin'),
            dict(tx='b', action='read', key='k90'),
            dict(tx='a', action='rollback'),
            dict(tx='b', action='read', key='k90'),
        ]
        result = simulate(operations)
        self.assertEqual(result['metrics']['blocked'], 1)
        self.assertEqual(result['events'][-1]['value'], None)

    def test_case_479(self):
        operations = [
            dict(tx='a', action='begin'),
            dict(tx='a', action='write', key='k91', value=479),
            dict(tx='b', action='begin'),
            dict(tx='b', action='read', key='k91'),
            dict(tx='a', action='commit'),
            dict(tx='b', action='read', key='k91'),
        ]
        result = simulate(operations)
        self.assertEqual(result['metrics']['blocked'], 1)
        self.assertEqual(result['events'][-1]['value'], 479)

    def test_case_480(self):
        operations = [
            dict(tx='a', action='begin'),
            dict(tx='a', action='write', key='k92', value=480),
            dict(tx='b', action='begin'),
            dict(tx='b', action='read', key='k92'),
            dict(tx='a', action='rollback'),
            dict(tx='b', action='read', key='k92'),
        ]
        result = simulate(operations)
        self.assertEqual(result['metrics']['blocked'], 1)
        self.assertEqual(result['events'][-1]['value'], None)

    def test_case_481(self):
        operations = [
            dict(tx='a', action='begin'),
            dict(tx='a', action='write', key='k93', value=481),
            dict(tx='b', action='begin'),
            dict(tx='b', action='read', key='k93'),
            dict(tx='a', action='commit'),
            dict(tx='b', action='read', key='k93'),
        ]
        result = simulate(operations)
        self.assertEqual(result['metrics']['blocked'], 1)
        self.assertEqual(result['events'][-1]['value'], 481)

    def test_case_482(self):
        operations = [
            dict(tx='a', action='begin'),
            dict(tx='a', action='write', key='k94', value=482),
            dict(tx='b', action='begin'),
            dict(tx='b', action='read', key='k94'),
            dict(tx='a', action='rollback'),
            dict(tx='b', action='read', key='k94'),
        ]
        result = simulate(operations)
        self.assertEqual(result['metrics']['blocked'], 1)
        self.assertEqual(result['events'][-1]['value'], None)

    def test_case_483(self):
        operations = [
            dict(tx='a', action='begin'),
            dict(tx='a', action='write', key='k95', value=483),
            dict(tx='b', action='begin'),
            dict(tx='b', action='read', key='k95'),
            dict(tx='a', action='commit'),
            dict(tx='b', action='read', key='k95'),
        ]
        result = simulate(operations)
        self.assertEqual(result['metrics']['blocked'], 1)
        self.assertEqual(result['events'][-1]['value'], 483)

    def test_case_484(self):
        operations = [
            dict(tx='a', action='begin'),
            dict(tx='a', action='write', key='k96', value=484),
            dict(tx='b', action='begin'),
            dict(tx='b', action='read', key='k96'),
            dict(tx='a', action='rollback'),
            dict(tx='b', action='read', key='k96'),
        ]
        result = simulate(operations)
        self.assertEqual(result['metrics']['blocked'], 1)
        self.assertEqual(result['events'][-1]['value'], None)

    def test_case_485(self):
        operations = [
            dict(tx='a', action='begin'),
            dict(tx='a', action='write', key='k0', value=485),
            dict(tx='b', action='begin'),
            dict(tx='b', action='read', key='k0'),
            dict(tx='a', action='commit'),
            dict(tx='b', action='read', key='k0'),
        ]
        result = simulate(operations)
        self.assertEqual(result['metrics']['blocked'], 1)
        self.assertEqual(result['events'][-1]['value'], 485)

    def test_case_486(self):
        operations = [
            dict(tx='a', action='begin'),
            dict(tx='a', action='write', key='k1', value=486),
            dict(tx='b', action='begin'),
            dict(tx='b', action='read', key='k1'),
            dict(tx='a', action='rollback'),
            dict(tx='b', action='read', key='k1'),
        ]
        result = simulate(operations)
        self.assertEqual(result['metrics']['blocked'], 1)
        self.assertEqual(result['events'][-1]['value'], None)

    def test_case_487(self):
        operations = [
            dict(tx='a', action='begin'),
            dict(tx='a', action='write', key='k2', value=487),
            dict(tx='b', action='begin'),
            dict(tx='b', action='read', key='k2'),
            dict(tx='a', action='commit'),
            dict(tx='b', action='read', key='k2'),
        ]
        result = simulate(operations)
        self.assertEqual(result['metrics']['blocked'], 1)
        self.assertEqual(result['events'][-1]['value'], 487)

    def test_case_488(self):
        operations = [
            dict(tx='a', action='begin'),
            dict(tx='a', action='write', key='k3', value=488),
            dict(tx='b', action='begin'),
            dict(tx='b', action='read', key='k3'),
            dict(tx='a', action='rollback'),
            dict(tx='b', action='read', key='k3'),
        ]
        result = simulate(operations)
        self.assertEqual(result['metrics']['blocked'], 1)
        self.assertEqual(result['events'][-1]['value'], None)

    def test_case_489(self):
        operations = [
            dict(tx='a', action='begin'),
            dict(tx='a', action='write', key='k4', value=489),
            dict(tx='b', action='begin'),
            dict(tx='b', action='read', key='k4'),
            dict(tx='a', action='commit'),
            dict(tx='b', action='read', key='k4'),
        ]
        result = simulate(operations)
        self.assertEqual(result['metrics']['blocked'], 1)
        self.assertEqual(result['events'][-1]['value'], 489)

    def test_case_490(self):
        operations = [
            dict(tx='a', action='begin'),
            dict(tx='a', action='write', key='k5', value=490),
            dict(tx='b', action='begin'),
            dict(tx='b', action='read', key='k5'),
            dict(tx='a', action='rollback'),
            dict(tx='b', action='read', key='k5'),
        ]
        result = simulate(operations)
        self.assertEqual(result['metrics']['blocked'], 1)
        self.assertEqual(result['events'][-1]['value'], None)

    def test_case_491(self):
        operations = [
            dict(tx='a', action='begin'),
            dict(tx='a', action='write', key='k6', value=491),
            dict(tx='b', action='begin'),
            dict(tx='b', action='read', key='k6'),
            dict(tx='a', action='commit'),
            dict(tx='b', action='read', key='k6'),
        ]
        result = simulate(operations)
        self.assertEqual(result['metrics']['blocked'], 1)
        self.assertEqual(result['events'][-1]['value'], 491)

    def test_case_492(self):
        operations = [
            dict(tx='a', action='begin'),
            dict(tx='a', action='write', key='k7', value=492),
            dict(tx='b', action='begin'),
            dict(tx='b', action='read', key='k7'),
            dict(tx='a', action='rollback'),
            dict(tx='b', action='read', key='k7'),
        ]
        result = simulate(operations)
        self.assertEqual(result['metrics']['blocked'], 1)
        self.assertEqual(result['events'][-1]['value'], None)

    def test_case_493(self):
        operations = [
            dict(tx='a', action='begin'),
            dict(tx='a', action='write', key='k8', value=493),
            dict(tx='b', action='begin'),
            dict(tx='b', action='read', key='k8'),
            dict(tx='a', action='commit'),
            dict(tx='b', action='read', key='k8'),
        ]
        result = simulate(operations)
        self.assertEqual(result['metrics']['blocked'], 1)
        self.assertEqual(result['events'][-1]['value'], 493)

    def test_case_494(self):
        operations = [
            dict(tx='a', action='begin'),
            dict(tx='a', action='write', key='k9', value=494),
            dict(tx='b', action='begin'),
            dict(tx='b', action='read', key='k9'),
            dict(tx='a', action='rollback'),
            dict(tx='b', action='read', key='k9'),
        ]
        result = simulate(operations)
        self.assertEqual(result['metrics']['blocked'], 1)
        self.assertEqual(result['events'][-1]['value'], None)

    def test_case_495(self):
        operations = [
            dict(tx='a', action='begin'),
            dict(tx='a', action='write', key='k10', value=495),
            dict(tx='b', action='begin'),
            dict(tx='b', action='read', key='k10'),
            dict(tx='a', action='commit'),
            dict(tx='b', action='read', key='k10'),
        ]
        result = simulate(operations)
        self.assertEqual(result['metrics']['blocked'], 1)
        self.assertEqual(result['events'][-1]['value'], 495)

    def test_case_496(self):
        operations = [
            dict(tx='a', action='begin'),
            dict(tx='a', action='write', key='k11', value=496),
            dict(tx='b', action='begin'),
            dict(tx='b', action='read', key='k11'),
            dict(tx='a', action='rollback'),
            dict(tx='b', action='read', key='k11'),
        ]
        result = simulate(operations)
        self.assertEqual(result['metrics']['blocked'], 1)
        self.assertEqual(result['events'][-1]['value'], None)

    def test_case_497(self):
        operations = [
            dict(tx='a', action='begin'),
            dict(tx='a', action='write', key='k12', value=497),
            dict(tx='b', action='begin'),
            dict(tx='b', action='read', key='k12'),
            dict(tx='a', action='commit'),
            dict(tx='b', action='read', key='k12'),
        ]
        result = simulate(operations)
        self.assertEqual(result['metrics']['blocked'], 1)
        self.assertEqual(result['events'][-1]['value'], 497)

    def test_case_498(self):
        operations = [
            dict(tx='a', action='begin'),
            dict(tx='a', action='write', key='k13', value=498),
            dict(tx='b', action='begin'),
            dict(tx='b', action='read', key='k13'),
            dict(tx='a', action='rollback'),
            dict(tx='b', action='read', key='k13'),
        ]
        result = simulate(operations)
        self.assertEqual(result['metrics']['blocked'], 1)
        self.assertEqual(result['events'][-1]['value'], None)

    def test_case_499(self):
        operations = [
            dict(tx='a', action='begin'),
            dict(tx='a', action='write', key='k14', value=499),
            dict(tx='b', action='begin'),
            dict(tx='b', action='read', key='k14'),
            dict(tx='a', action='commit'),
            dict(tx='b', action='read', key='k14'),
        ]
        result = simulate(operations)
        self.assertEqual(result['metrics']['blocked'], 1)
        self.assertEqual(result['events'][-1]['value'], 499)

    def test_case_500(self):
        operations = [
            dict(tx='a', action='begin'),
            dict(tx='a', action='write', key='k15', value=500),
            dict(tx='b', action='begin'),
            dict(tx='b', action='read', key='k15'),
            dict(tx='a', action='rollback'),
            dict(tx='b', action='read', key='k15'),
        ]
        result = simulate(operations)
        self.assertEqual(result['metrics']['blocked'], 1)
        self.assertEqual(result['events'][-1]['value'], None)

    def test_case_501(self):
        operations = [
            dict(tx='a', action='begin'),
            dict(tx='a', action='write', key='k16', value=501),
            dict(tx='b', action='begin'),
            dict(tx='b', action='read', key='k16'),
            dict(tx='a', action='commit'),
            dict(tx='b', action='read', key='k16'),
        ]
        result = simulate(operations)
        self.assertEqual(result['metrics']['blocked'], 1)
        self.assertEqual(result['events'][-1]['value'], 501)

    def test_case_502(self):
        operations = [
            dict(tx='a', action='begin'),
            dict(tx='a', action='write', key='k17', value=502),
            dict(tx='b', action='begin'),
            dict(tx='b', action='read', key='k17'),
            dict(tx='a', action='rollback'),
            dict(tx='b', action='read', key='k17'),
        ]
        result = simulate(operations)
        self.assertEqual(result['metrics']['blocked'], 1)
        self.assertEqual(result['events'][-1]['value'], None)

    def test_case_503(self):
        operations = [
            dict(tx='a', action='begin'),
            dict(tx='a', action='write', key='k18', value=503),
            dict(tx='b', action='begin'),
            dict(tx='b', action='read', key='k18'),
            dict(tx='a', action='commit'),
            dict(tx='b', action='read', key='k18'),
        ]
        result = simulate(operations)
        self.assertEqual(result['metrics']['blocked'], 1)
        self.assertEqual(result['events'][-1]['value'], 503)

    def test_case_504(self):
        operations = [
            dict(tx='a', action='begin'),
            dict(tx='a', action='write', key='k19', value=504),
            dict(tx='b', action='begin'),
            dict(tx='b', action='read', key='k19'),
            dict(tx='a', action='rollback'),
            dict(tx='b', action='read', key='k19'),
        ]
        result = simulate(operations)
        self.assertEqual(result['metrics']['blocked'], 1)
        self.assertEqual(result['events'][-1]['value'], None)

    def test_case_505(self):
        operations = [
            dict(tx='a', action='begin'),
            dict(tx='a', action='write', key='k20', value=505),
            dict(tx='b', action='begin'),
            dict(tx='b', action='read', key='k20'),
            dict(tx='a', action='commit'),
            dict(tx='b', action='read', key='k20'),
        ]
        result = simulate(operations)
        self.assertEqual(result['metrics']['blocked'], 1)
        self.assertEqual(result['events'][-1]['value'], 505)

    def test_case_506(self):
        operations = [
            dict(tx='a', action='begin'),
            dict(tx='a', action='write', key='k21', value=506),
            dict(tx='b', action='begin'),
            dict(tx='b', action='read', key='k21'),
            dict(tx='a', action='rollback'),
            dict(tx='b', action='read', key='k21'),
        ]
        result = simulate(operations)
        self.assertEqual(result['metrics']['blocked'], 1)
        self.assertEqual(result['events'][-1]['value'], None)

    def test_case_507(self):
        operations = [
            dict(tx='a', action='begin'),
            dict(tx='a', action='write', key='k22', value=507),
            dict(tx='b', action='begin'),
            dict(tx='b', action='read', key='k22'),
            dict(tx='a', action='commit'),
            dict(tx='b', action='read', key='k22'),
        ]
        result = simulate(operations)
        self.assertEqual(result['metrics']['blocked'], 1)
        self.assertEqual(result['events'][-1]['value'], 507)

    def test_case_508(self):
        operations = [
            dict(tx='a', action='begin'),
            dict(tx='a', action='write', key='k23', value=508),
            dict(tx='b', action='begin'),
            dict(tx='b', action='read', key='k23'),
            dict(tx='a', action='rollback'),
            dict(tx='b', action='read', key='k23'),
        ]
        result = simulate(operations)
        self.assertEqual(result['metrics']['blocked'], 1)
        self.assertEqual(result['events'][-1]['value'], None)

    def test_case_509(self):
        operations = [
            dict(tx='a', action='begin'),
            dict(tx='a', action='write', key='k24', value=509),
            dict(tx='b', action='begin'),
            dict(tx='b', action='read', key='k24'),
            dict(tx='a', action='commit'),
            dict(tx='b', action='read', key='k24'),
        ]
        result = simulate(operations)
        self.assertEqual(result['metrics']['blocked'], 1)
        self.assertEqual(result['events'][-1]['value'], 509)

    def test_case_510(self):
        operations = [
            dict(tx='a', action='begin'),
            dict(tx='a', action='write', key='k25', value=510),
            dict(tx='b', action='begin'),
            dict(tx='b', action='read', key='k25'),
            dict(tx='a', action='rollback'),
            dict(tx='b', action='read', key='k25'),
        ]
        result = simulate(operations)
        self.assertEqual(result['metrics']['blocked'], 1)
        self.assertEqual(result['events'][-1]['value'], None)

    def test_case_511(self):
        operations = [
            dict(tx='a', action='begin'),
            dict(tx='a', action='write', key='k26', value=511),
            dict(tx='b', action='begin'),
            dict(tx='b', action='read', key='k26'),
            dict(tx='a', action='commit'),
            dict(tx='b', action='read', key='k26'),
        ]
        result = simulate(operations)
        self.assertEqual(result['metrics']['blocked'], 1)
        self.assertEqual(result['events'][-1]['value'], 511)

    def test_case_512(self):
        operations = [
            dict(tx='a', action='begin'),
            dict(tx='a', action='write', key='k27', value=512),
            dict(tx='b', action='begin'),
            dict(tx='b', action='read', key='k27'),
            dict(tx='a', action='rollback'),
            dict(tx='b', action='read', key='k27'),
        ]
        result = simulate(operations)
        self.assertEqual(result['metrics']['blocked'], 1)
        self.assertEqual(result['events'][-1]['value'], None)

    def test_case_513(self):
        operations = [
            dict(tx='a', action='begin'),
            dict(tx='a', action='write', key='k28', value=513),
            dict(tx='b', action='begin'),
            dict(tx='b', action='read', key='k28'),
            dict(tx='a', action='commit'),
            dict(tx='b', action='read', key='k28'),
        ]
        result = simulate(operations)
        self.assertEqual(result['metrics']['blocked'], 1)
        self.assertEqual(result['events'][-1]['value'], 513)

    def test_case_514(self):
        operations = [
            dict(tx='a', action='begin'),
            dict(tx='a', action='write', key='k29', value=514),
            dict(tx='b', action='begin'),
            dict(tx='b', action='read', key='k29'),
            dict(tx='a', action='rollback'),
            dict(tx='b', action='read', key='k29'),
        ]
        result = simulate(operations)
        self.assertEqual(result['metrics']['blocked'], 1)
        self.assertEqual(result['events'][-1]['value'], None)

    def test_case_515(self):
        operations = [
            dict(tx='a', action='begin'),
            dict(tx='a', action='write', key='k30', value=515),
            dict(tx='b', action='begin'),
            dict(tx='b', action='read', key='k30'),
            dict(tx='a', action='commit'),
            dict(tx='b', action='read', key='k30'),
        ]
        result = simulate(operations)
        self.assertEqual(result['metrics']['blocked'], 1)
        self.assertEqual(result['events'][-1]['value'], 515)

    def test_case_516(self):
        operations = [
            dict(tx='a', action='begin'),
            dict(tx='a', action='write', key='k31', value=516),
            dict(tx='b', action='begin'),
            dict(tx='b', action='read', key='k31'),
            dict(tx='a', action='rollback'),
            dict(tx='b', action='read', key='k31'),
        ]
        result = simulate(operations)
        self.assertEqual(result['metrics']['blocked'], 1)
        self.assertEqual(result['events'][-1]['value'], None)

    def test_case_517(self):
        operations = [
            dict(tx='a', action='begin'),
            dict(tx='a', action='write', key='k32', value=517),
            dict(tx='b', action='begin'),
            dict(tx='b', action='read', key='k32'),
            dict(tx='a', action='commit'),
            dict(tx='b', action='read', key='k32'),
        ]
        result = simulate(operations)
        self.assertEqual(result['metrics']['blocked'], 1)
        self.assertEqual(result['events'][-1]['value'], 517)

    def test_case_518(self):
        operations = [
            dict(tx='a', action='begin'),
            dict(tx='a', action='write', key='k33', value=518),
            dict(tx='b', action='begin'),
            dict(tx='b', action='read', key='k33'),
            dict(tx='a', action='rollback'),
            dict(tx='b', action='read', key='k33'),
        ]
        result = simulate(operations)
        self.assertEqual(result['metrics']['blocked'], 1)
        self.assertEqual(result['events'][-1]['value'], None)

    def test_case_519(self):
        operations = [
            dict(tx='a', action='begin'),
            dict(tx='a', action='write', key='k34', value=519),
            dict(tx='b', action='begin'),
            dict(tx='b', action='read', key='k34'),
            dict(tx='a', action='commit'),
            dict(tx='b', action='read', key='k34'),
        ]
        result = simulate(operations)
        self.assertEqual(result['metrics']['blocked'], 1)
        self.assertEqual(result['events'][-1]['value'], 519)

    def test_case_520(self):
        operations = [
            dict(tx='a', action='begin'),
            dict(tx='a', action='write', key='k35', value=520),
            dict(tx='b', action='begin'),
            dict(tx='b', action='read', key='k35'),
            dict(tx='a', action='rollback'),
            dict(tx='b', action='read', key='k35'),
        ]
        result = simulate(operations)
        self.assertEqual(result['metrics']['blocked'], 1)
        self.assertEqual(result['events'][-1]['value'], None)

    def test_case_521(self):
        operations = [
            dict(tx='a', action='begin'),
            dict(tx='a', action='write', key='k36', value=521),
            dict(tx='b', action='begin'),
            dict(tx='b', action='read', key='k36'),
            dict(tx='a', action='commit'),
            dict(tx='b', action='read', key='k36'),
        ]
        result = simulate(operations)
        self.assertEqual(result['metrics']['blocked'], 1)
        self.assertEqual(result['events'][-1]['value'], 521)

    def test_case_522(self):
        operations = [
            dict(tx='a', action='begin'),
            dict(tx='a', action='write', key='k37', value=522),
            dict(tx='b', action='begin'),
            dict(tx='b', action='read', key='k37'),
            dict(tx='a', action='rollback'),
            dict(tx='b', action='read', key='k37'),
        ]
        result = simulate(operations)
        self.assertEqual(result['metrics']['blocked'], 1)
        self.assertEqual(result['events'][-1]['value'], None)

    def test_case_523(self):
        operations = [
            dict(tx='a', action='begin'),
            dict(tx='a', action='write', key='k38', value=523),
            dict(tx='b', action='begin'),
            dict(tx='b', action='read', key='k38'),
            dict(tx='a', action='commit'),
            dict(tx='b', action='read', key='k38'),
        ]
        result = simulate(operations)
        self.assertEqual(result['metrics']['blocked'], 1)
        self.assertEqual(result['events'][-1]['value'], 523)

    def test_case_524(self):
        operations = [
            dict(tx='a', action='begin'),
            dict(tx='a', action='write', key='k39', value=524),
            dict(tx='b', action='begin'),
            dict(tx='b', action='read', key='k39'),
            dict(tx='a', action='rollback'),
            dict(tx='b', action='read', key='k39'),
        ]
        result = simulate(operations)
        self.assertEqual(result['metrics']['blocked'], 1)
        self.assertEqual(result['events'][-1]['value'], None)

    def test_case_525(self):
        operations = [
            dict(tx='a', action='begin'),
            dict(tx='a', action='write', key='k40', value=525),
            dict(tx='b', action='begin'),
            dict(tx='b', action='read', key='k40'),
            dict(tx='a', action='commit'),
            dict(tx='b', action='read', key='k40'),
        ]
        result = simulate(operations)
        self.assertEqual(result['metrics']['blocked'], 1)
        self.assertEqual(result['events'][-1]['value'], 525)

    def test_case_526(self):
        operations = [
            dict(tx='a', action='begin'),
            dict(tx='a', action='write', key='k41', value=526),
            dict(tx='b', action='begin'),
            dict(tx='b', action='read', key='k41'),
            dict(tx='a', action='rollback'),
            dict(tx='b', action='read', key='k41'),
        ]
        result = simulate(operations)
        self.assertEqual(result['metrics']['blocked'], 1)
        self.assertEqual(result['events'][-1]['value'], None)

    def test_case_527(self):
        operations = [
            dict(tx='a', action='begin'),
            dict(tx='a', action='write', key='k42', value=527),
            dict(tx='b', action='begin'),
            dict(tx='b', action='read', key='k42'),
            dict(tx='a', action='commit'),
            dict(tx='b', action='read', key='k42'),
        ]
        result = simulate(operations)
        self.assertEqual(result['metrics']['blocked'], 1)
        self.assertEqual(result['events'][-1]['value'], 527)

    def test_case_528(self):
        operations = [
            dict(tx='a', action='begin'),
            dict(tx='a', action='write', key='k43', value=528),
            dict(tx='b', action='begin'),
            dict(tx='b', action='read', key='k43'),
            dict(tx='a', action='rollback'),
            dict(tx='b', action='read', key='k43'),
        ]
        result = simulate(operations)
        self.assertEqual(result['metrics']['blocked'], 1)
        self.assertEqual(result['events'][-1]['value'], None)

    def test_case_529(self):
        operations = [
            dict(tx='a', action='begin'),
            dict(tx='a', action='write', key='k44', value=529),
            dict(tx='b', action='begin'),
            dict(tx='b', action='read', key='k44'),
            dict(tx='a', action='commit'),
            dict(tx='b', action='read', key='k44'),
        ]
        result = simulate(operations)
        self.assertEqual(result['metrics']['blocked'], 1)
        self.assertEqual(result['events'][-1]['value'], 529)

    def test_case_530(self):
        operations = [
            dict(tx='a', action='begin'),
            dict(tx='a', action='write', key='k45', value=530),
            dict(tx='b', action='begin'),
            dict(tx='b', action='read', key='k45'),
            dict(tx='a', action='rollback'),
            dict(tx='b', action='read', key='k45'),
        ]
        result = simulate(operations)
        self.assertEqual(result['metrics']['blocked'], 1)
        self.assertEqual(result['events'][-1]['value'], None)

    def test_case_531(self):
        operations = [
            dict(tx='a', action='begin'),
            dict(tx='a', action='write', key='k46', value=531),
            dict(tx='b', action='begin'),
            dict(tx='b', action='read', key='k46'),
            dict(tx='a', action='commit'),
            dict(tx='b', action='read', key='k46'),
        ]
        result = simulate(operations)
        self.assertEqual(result['metrics']['blocked'], 1)
        self.assertEqual(result['events'][-1]['value'], 531)

    def test_case_532(self):
        operations = [
            dict(tx='a', action='begin'),
            dict(tx='a', action='write', key='k47', value=532),
            dict(tx='b', action='begin'),
            dict(tx='b', action='read', key='k47'),
            dict(tx='a', action='rollback'),
            dict(tx='b', action='read', key='k47'),
        ]
        result = simulate(operations)
        self.assertEqual(result['metrics']['blocked'], 1)
        self.assertEqual(result['events'][-1]['value'], None)

    def test_case_533(self):
        operations = [
            dict(tx='a', action='begin'),
            dict(tx='a', action='write', key='k48', value=533),
            dict(tx='b', action='begin'),
            dict(tx='b', action='read', key='k48'),
            dict(tx='a', action='commit'),
            dict(tx='b', action='read', key='k48'),
        ]
        result = simulate(operations)
        self.assertEqual(result['metrics']['blocked'], 1)
        self.assertEqual(result['events'][-1]['value'], 533)

    def test_case_534(self):
        operations = [
            dict(tx='a', action='begin'),
            dict(tx='a', action='write', key='k49', value=534),
            dict(tx='b', action='begin'),
            dict(tx='b', action='read', key='k49'),
            dict(tx='a', action='rollback'),
            dict(tx='b', action='read', key='k49'),
        ]
        result = simulate(operations)
        self.assertEqual(result['metrics']['blocked'], 1)
        self.assertEqual(result['events'][-1]['value'], None)

    def test_case_535(self):
        operations = [
            dict(tx='a', action='begin'),
            dict(tx='a', action='write', key='k50', value=535),
            dict(tx='b', action='begin'),
            dict(tx='b', action='read', key='k50'),
            dict(tx='a', action='commit'),
            dict(tx='b', action='read', key='k50'),
        ]
        result = simulate(operations)
        self.assertEqual(result['metrics']['blocked'], 1)
        self.assertEqual(result['events'][-1]['value'], 535)

    def test_case_536(self):
        operations = [
            dict(tx='a', action='begin'),
            dict(tx='a', action='write', key='k51', value=536),
            dict(tx='b', action='begin'),
            dict(tx='b', action='read', key='k51'),
            dict(tx='a', action='rollback'),
            dict(tx='b', action='read', key='k51'),
        ]
        result = simulate(operations)
        self.assertEqual(result['metrics']['blocked'], 1)
        self.assertEqual(result['events'][-1]['value'], None)

    def test_case_537(self):
        operations = [
            dict(tx='a', action='begin'),
            dict(tx='a', action='write', key='k52', value=537),
            dict(tx='b', action='begin'),
            dict(tx='b', action='read', key='k52'),
            dict(tx='a', action='commit'),
            dict(tx='b', action='read', key='k52'),
        ]
        result = simulate(operations)
        self.assertEqual(result['metrics']['blocked'], 1)
        self.assertEqual(result['events'][-1]['value'], 537)

    def test_case_538(self):
        operations = [
            dict(tx='a', action='begin'),
            dict(tx='a', action='write', key='k53', value=538),
            dict(tx='b', action='begin'),
            dict(tx='b', action='read', key='k53'),
            dict(tx='a', action='rollback'),
            dict(tx='b', action='read', key='k53'),
        ]
        result = simulate(operations)
        self.assertEqual(result['metrics']['blocked'], 1)
        self.assertEqual(result['events'][-1]['value'], None)

    def test_case_539(self):
        operations = [
            dict(tx='a', action='begin'),
            dict(tx='a', action='write', key='k54', value=539),
            dict(tx='b', action='begin'),
            dict(tx='b', action='read', key='k54'),
            dict(tx='a', action='commit'),
            dict(tx='b', action='read', key='k54'),
        ]
        result = simulate(operations)
        self.assertEqual(result['metrics']['blocked'], 1)
        self.assertEqual(result['events'][-1]['value'], 539)

    def test_case_540(self):
        operations = [
            dict(tx='a', action='begin'),
            dict(tx='a', action='write', key='k55', value=540),
            dict(tx='b', action='begin'),
            dict(tx='b', action='read', key='k55'),
            dict(tx='a', action='rollback'),
            dict(tx='b', action='read', key='k55'),
        ]
        result = simulate(operations)
        self.assertEqual(result['metrics']['blocked'], 1)
        self.assertEqual(result['events'][-1]['value'], None)

    def test_case_541(self):
        operations = [
            dict(tx='a', action='begin'),
            dict(tx='a', action='write', key='k56', value=541),
            dict(tx='b', action='begin'),
            dict(tx='b', action='read', key='k56'),
            dict(tx='a', action='commit'),
            dict(tx='b', action='read', key='k56'),
        ]
        result = simulate(operations)
        self.assertEqual(result['metrics']['blocked'], 1)
        self.assertEqual(result['events'][-1]['value'], 541)

    def test_case_542(self):
        operations = [
            dict(tx='a', action='begin'),
            dict(tx='a', action='write', key='k57', value=542),
            dict(tx='b', action='begin'),
            dict(tx='b', action='read', key='k57'),
            dict(tx='a', action='rollback'),
            dict(tx='b', action='read', key='k57'),
        ]
        result = simulate(operations)
        self.assertEqual(result['metrics']['blocked'], 1)
        self.assertEqual(result['events'][-1]['value'], None)

    def test_case_543(self):
        operations = [
            dict(tx='a', action='begin'),
            dict(tx='a', action='write', key='k58', value=543),
            dict(tx='b', action='begin'),
            dict(tx='b', action='read', key='k58'),
            dict(tx='a', action='commit'),
            dict(tx='b', action='read', key='k58'),
        ]
        result = simulate(operations)
        self.assertEqual(result['metrics']['blocked'], 1)
        self.assertEqual(result['events'][-1]['value'], 543)

    def test_case_544(self):
        operations = [
            dict(tx='a', action='begin'),
            dict(tx='a', action='write', key='k59', value=544),
            dict(tx='b', action='begin'),
            dict(tx='b', action='read', key='k59'),
            dict(tx='a', action='rollback'),
            dict(tx='b', action='read', key='k59'),
        ]
        result = simulate(operations)
        self.assertEqual(result['metrics']['blocked'], 1)
        self.assertEqual(result['events'][-1]['value'], None)

    def test_case_545(self):
        operations = [
            dict(tx='a', action='begin'),
            dict(tx='a', action='write', key='k60', value=545),
            dict(tx='b', action='begin'),
            dict(tx='b', action='read', key='k60'),
            dict(tx='a', action='commit'),
            dict(tx='b', action='read', key='k60'),
        ]
        result = simulate(operations)
        self.assertEqual(result['metrics']['blocked'], 1)
        self.assertEqual(result['events'][-1]['value'], 545)

    def test_case_546(self):
        operations = [
            dict(tx='a', action='begin'),
            dict(tx='a', action='write', key='k61', value=546),
            dict(tx='b', action='begin'),
            dict(tx='b', action='read', key='k61'),
            dict(tx='a', action='rollback'),
            dict(tx='b', action='read', key='k61'),
        ]
        result = simulate(operations)
        self.assertEqual(result['metrics']['blocked'], 1)
        self.assertEqual(result['events'][-1]['value'], None)

    def test_case_547(self):
        operations = [
            dict(tx='a', action='begin'),
            dict(tx='a', action='write', key='k62', value=547),
            dict(tx='b', action='begin'),
            dict(tx='b', action='read', key='k62'),
            dict(tx='a', action='commit'),
            dict(tx='b', action='read', key='k62'),
        ]
        result = simulate(operations)
        self.assertEqual(result['metrics']['blocked'], 1)
        self.assertEqual(result['events'][-1]['value'], 547)

    def test_case_548(self):
        operations = [
            dict(tx='a', action='begin'),
            dict(tx='a', action='write', key='k63', value=548),
            dict(tx='b', action='begin'),
            dict(tx='b', action='read', key='k63'),
            dict(tx='a', action='rollback'),
            dict(tx='b', action='read', key='k63'),
        ]
        result = simulate(operations)
        self.assertEqual(result['metrics']['blocked'], 1)
        self.assertEqual(result['events'][-1]['value'], None)

    def test_case_549(self):
        operations = [
            dict(tx='a', action='begin'),
            dict(tx='a', action='write', key='k64', value=549),
            dict(tx='b', action='begin'),
            dict(tx='b', action='read', key='k64'),
            dict(tx='a', action='commit'),
            dict(tx='b', action='read', key='k64'),
        ]
        result = simulate(operations)
        self.assertEqual(result['metrics']['blocked'], 1)
        self.assertEqual(result['events'][-1]['value'], 549)

    def test_case_550(self):
        operations = [
            dict(tx='a', action='begin'),
            dict(tx='a', action='write', key='k65', value=550),
            dict(tx='b', action='begin'),
            dict(tx='b', action='read', key='k65'),
            dict(tx='a', action='rollback'),
            dict(tx='b', action='read', key='k65'),
        ]
        result = simulate(operations)
        self.assertEqual(result['metrics']['blocked'], 1)
        self.assertEqual(result['events'][-1]['value'], None)

    def test_case_551(self):
        operations = [
            dict(tx='a', action='begin'),
            dict(tx='a', action='write', key='k66', value=551),
            dict(tx='b', action='begin'),
            dict(tx='b', action='read', key='k66'),
            dict(tx='a', action='commit'),
            dict(tx='b', action='read', key='k66'),
        ]
        result = simulate(operations)
        self.assertEqual(result['metrics']['blocked'], 1)
        self.assertEqual(result['events'][-1]['value'], 551)

    def test_case_552(self):
        operations = [
            dict(tx='a', action='begin'),
            dict(tx='a', action='write', key='k67', value=552),
            dict(tx='b', action='begin'),
            dict(tx='b', action='read', key='k67'),
            dict(tx='a', action='rollback'),
            dict(tx='b', action='read', key='k67'),
        ]
        result = simulate(operations)
        self.assertEqual(result['metrics']['blocked'], 1)
        self.assertEqual(result['events'][-1]['value'], None)

    def test_case_553(self):
        operations = [
            dict(tx='a', action='begin'),
            dict(tx='a', action='write', key='k68', value=553),
            dict(tx='b', action='begin'),
            dict(tx='b', action='read', key='k68'),
            dict(tx='a', action='commit'),
            dict(tx='b', action='read', key='k68'),
        ]
        result = simulate(operations)
        self.assertEqual(result['metrics']['blocked'], 1)
        self.assertEqual(result['events'][-1]['value'], 553)

    def test_case_554(self):
        operations = [
            dict(tx='a', action='begin'),
            dict(tx='a', action='write', key='k69', value=554),
            dict(tx='b', action='begin'),
            dict(tx='b', action='read', key='k69'),
            dict(tx='a', action='rollback'),
            dict(tx='b', action='read', key='k69'),
        ]
        result = simulate(operations)
        self.assertEqual(result['metrics']['blocked'], 1)
        self.assertEqual(result['events'][-1]['value'], None)

    def test_case_555(self):
        operations = [
            dict(tx='a', action='begin'),
            dict(tx='a', action='write', key='k70', value=555),
            dict(tx='b', action='begin'),
            dict(tx='b', action='read', key='k70'),
            dict(tx='a', action='commit'),
            dict(tx='b', action='read', key='k70'),
        ]
        result = simulate(operations)
        self.assertEqual(result['metrics']['blocked'], 1)
        self.assertEqual(result['events'][-1]['value'], 555)

    def test_case_556(self):
        operations = [
            dict(tx='a', action='begin'),
            dict(tx='a', action='write', key='k71', value=556),
            dict(tx='b', action='begin'),
            dict(tx='b', action='read', key='k71'),
            dict(tx='a', action='rollback'),
            dict(tx='b', action='read', key='k71'),
        ]
        result = simulate(operations)
        self.assertEqual(result['metrics']['blocked'], 1)
        self.assertEqual(result['events'][-1]['value'], None)

    def test_case_557(self):
        operations = [
            dict(tx='a', action='begin'),
            dict(tx='a', action='write', key='k72', value=557),
            dict(tx='b', action='begin'),
            dict(tx='b', action='read', key='k72'),
            dict(tx='a', action='commit'),
            dict(tx='b', action='read', key='k72'),
        ]
        result = simulate(operations)
        self.assertEqual(result['metrics']['blocked'], 1)
        self.assertEqual(result['events'][-1]['value'], 557)

    def test_case_558(self):
        operations = [
            dict(tx='a', action='begin'),
            dict(tx='a', action='write', key='k73', value=558),
            dict(tx='b', action='begin'),
            dict(tx='b', action='read', key='k73'),
            dict(tx='a', action='rollback'),
            dict(tx='b', action='read', key='k73'),
        ]
        result = simulate(operations)
        self.assertEqual(result['metrics']['blocked'], 1)
        self.assertEqual(result['events'][-1]['value'], None)

    def test_case_559(self):
        operations = [
            dict(tx='a', action='begin'),
            dict(tx='a', action='write', key='k74', value=559),
            dict(tx='b', action='begin'),
            dict(tx='b', action='read', key='k74'),
            dict(tx='a', action='commit'),
            dict(tx='b', action='read', key='k74'),
        ]
        result = simulate(operations)
        self.assertEqual(result['metrics']['blocked'], 1)
        self.assertEqual(result['events'][-1]['value'], 559)

    def test_case_560(self):
        operations = [
            dict(tx='a', action='begin'),
            dict(tx='a', action='write', key='k75', value=560),
            dict(tx='b', action='begin'),
            dict(tx='b', action='read', key='k75'),
            dict(tx='a', action='rollback'),
            dict(tx='b', action='read', key='k75'),
        ]
        result = simulate(operations)
        self.assertEqual(result['metrics']['blocked'], 1)
        self.assertEqual(result['events'][-1]['value'], None)

    def test_case_561(self):
        operations = [
            dict(tx='a', action='begin'),
            dict(tx='a', action='write', key='k76', value=561),
            dict(tx='b', action='begin'),
            dict(tx='b', action='read', key='k76'),
            dict(tx='a', action='commit'),
            dict(tx='b', action='read', key='k76'),
        ]
        result = simulate(operations)
        self.assertEqual(result['metrics']['blocked'], 1)
        self.assertEqual(result['events'][-1]['value'], 561)

    def test_case_562(self):
        operations = [
            dict(tx='a', action='begin'),
            dict(tx='a', action='write', key='k77', value=562),
            dict(tx='b', action='begin'),
            dict(tx='b', action='read', key='k77'),
            dict(tx='a', action='rollback'),
            dict(tx='b', action='read', key='k77'),
        ]
        result = simulate(operations)
        self.assertEqual(result['metrics']['blocked'], 1)
        self.assertEqual(result['events'][-1]['value'], None)

    def test_case_563(self):
        operations = [
            dict(tx='a', action='begin'),
            dict(tx='a', action='write', key='k78', value=563),
            dict(tx='b', action='begin'),
            dict(tx='b', action='read', key='k78'),
            dict(tx='a', action='commit'),
            dict(tx='b', action='read', key='k78'),
        ]
        result = simulate(operations)
        self.assertEqual(result['metrics']['blocked'], 1)
        self.assertEqual(result['events'][-1]['value'], 563)

    def test_case_564(self):
        operations = [
            dict(tx='a', action='begin'),
            dict(tx='a', action='write', key='k79', value=564),
            dict(tx='b', action='begin'),
            dict(tx='b', action='read', key='k79'),
            dict(tx='a', action='rollback'),
            dict(tx='b', action='read', key='k79'),
        ]
        result = simulate(operations)
        self.assertEqual(result['metrics']['blocked'], 1)
        self.assertEqual(result['events'][-1]['value'], None)

    def test_case_565(self):
        operations = [
            dict(tx='a', action='begin'),
            dict(tx='a', action='write', key='k80', value=565),
            dict(tx='b', action='begin'),
            dict(tx='b', action='read', key='k80'),
            dict(tx='a', action='commit'),
            dict(tx='b', action='read', key='k80'),
        ]
        result = simulate(operations)
        self.assertEqual(result['metrics']['blocked'], 1)
        self.assertEqual(result['events'][-1]['value'], 565)

    def test_case_566(self):
        operations = [
            dict(tx='a', action='begin'),
            dict(tx='a', action='write', key='k81', value=566),
            dict(tx='b', action='begin'),
            dict(tx='b', action='read', key='k81'),
            dict(tx='a', action='rollback'),
            dict(tx='b', action='read', key='k81'),
        ]
        result = simulate(operations)
        self.assertEqual(result['metrics']['blocked'], 1)
        self.assertEqual(result['events'][-1]['value'], None)

    def test_case_567(self):
        operations = [
            dict(tx='a', action='begin'),
            dict(tx='a', action='write', key='k82', value=567),
            dict(tx='b', action='begin'),
            dict(tx='b', action='read', key='k82'),
            dict(tx='a', action='commit'),
            dict(tx='b', action='read', key='k82'),
        ]
        result = simulate(operations)
        self.assertEqual(result['metrics']['blocked'], 1)
        self.assertEqual(result['events'][-1]['value'], 567)

    def test_case_568(self):
        operations = [
            dict(tx='a', action='begin'),
            dict(tx='a', action='write', key='k83', value=568),
            dict(tx='b', action='begin'),
            dict(tx='b', action='read', key='k83'),
            dict(tx='a', action='rollback'),
            dict(tx='b', action='read', key='k83'),
        ]
        result = simulate(operations)
        self.assertEqual(result['metrics']['blocked'], 1)
        self.assertEqual(result['events'][-1]['value'], None)

    def test_case_569(self):
        operations = [
            dict(tx='a', action='begin'),
            dict(tx='a', action='write', key='k84', value=569),
            dict(tx='b', action='begin'),
            dict(tx='b', action='read', key='k84'),
            dict(tx='a', action='commit'),
            dict(tx='b', action='read', key='k84'),
        ]
        result = simulate(operations)
        self.assertEqual(result['metrics']['blocked'], 1)
        self.assertEqual(result['events'][-1]['value'], 569)

    def test_case_570(self):
        operations = [
            dict(tx='a', action='begin'),
            dict(tx='a', action='write', key='k85', value=570),
            dict(tx='b', action='begin'),
            dict(tx='b', action='read', key='k85'),
            dict(tx='a', action='rollback'),
            dict(tx='b', action='read', key='k85'),
        ]
        result = simulate(operations)
        self.assertEqual(result['metrics']['blocked'], 1)
        self.assertEqual(result['events'][-1]['value'], None)

    def test_case_571(self):
        operations = [
            dict(tx='a', action='begin'),
            dict(tx='a', action='write', key='k86', value=571),
            dict(tx='b', action='begin'),
            dict(tx='b', action='read', key='k86'),
            dict(tx='a', action='commit'),
            dict(tx='b', action='read', key='k86'),
        ]
        result = simulate(operations)
        self.assertEqual(result['metrics']['blocked'], 1)
        self.assertEqual(result['events'][-1]['value'], 571)

    def test_case_572(self):
        operations = [
            dict(tx='a', action='begin'),
            dict(tx='a', action='write', key='k87', value=572),
            dict(tx='b', action='begin'),
            dict(tx='b', action='read', key='k87'),
            dict(tx='a', action='rollback'),
            dict(tx='b', action='read', key='k87'),
        ]
        result = simulate(operations)
        self.assertEqual(result['metrics']['blocked'], 1)
        self.assertEqual(result['events'][-1]['value'], None)

    def test_case_573(self):
        operations = [
            dict(tx='a', action='begin'),
            dict(tx='a', action='write', key='k88', value=573),
            dict(tx='b', action='begin'),
            dict(tx='b', action='read', key='k88'),
            dict(tx='a', action='commit'),
            dict(tx='b', action='read', key='k88'),
        ]
        result = simulate(operations)
        self.assertEqual(result['metrics']['blocked'], 1)
        self.assertEqual(result['events'][-1]['value'], 573)

    def test_case_574(self):
        operations = [
            dict(tx='a', action='begin'),
            dict(tx='a', action='write', key='k89', value=574),
            dict(tx='b', action='begin'),
            dict(tx='b', action='read', key='k89'),
            dict(tx='a', action='rollback'),
            dict(tx='b', action='read', key='k89'),
        ]
        result = simulate(operations)
        self.assertEqual(result['metrics']['blocked'], 1)
        self.assertEqual(result['events'][-1]['value'], None)

    def test_case_575(self):
        operations = [
            dict(tx='a', action='begin'),
            dict(tx='a', action='write', key='k90', value=575),
            dict(tx='b', action='begin'),
            dict(tx='b', action='read', key='k90'),
            dict(tx='a', action='commit'),
            dict(tx='b', action='read', key='k90'),
        ]
        result = simulate(operations)
        self.assertEqual(result['metrics']['blocked'], 1)
        self.assertEqual(result['events'][-1]['value'], 575)

    def test_case_576(self):
        operations = [
            dict(tx='a', action='begin'),
            dict(tx='a', action='write', key='k91', value=576),
            dict(tx='b', action='begin'),
            dict(tx='b', action='read', key='k91'),
            dict(tx='a', action='rollback'),
            dict(tx='b', action='read', key='k91'),
        ]
        result = simulate(operations)
        self.assertEqual(result['metrics']['blocked'], 1)
        self.assertEqual(result['events'][-1]['value'], None)

    def test_case_577(self):
        operations = [
            dict(tx='a', action='begin'),
            dict(tx='a', action='write', key='k92', value=577),
            dict(tx='b', action='begin'),
            dict(tx='b', action='read', key='k92'),
            dict(tx='a', action='commit'),
            dict(tx='b', action='read', key='k92'),
        ]
        result = simulate(operations)
        self.assertEqual(result['metrics']['blocked'], 1)
        self.assertEqual(result['events'][-1]['value'], 577)

    def test_case_578(self):
        operations = [
            dict(tx='a', action='begin'),
            dict(tx='a', action='write', key='k93', value=578),
            dict(tx='b', action='begin'),
            dict(tx='b', action='read', key='k93'),
            dict(tx='a', action='rollback'),
            dict(tx='b', action='read', key='k93'),
        ]
        result = simulate(operations)
        self.assertEqual(result['metrics']['blocked'], 1)
        self.assertEqual(result['events'][-1]['value'], None)

    def test_case_579(self):
        operations = [
            dict(tx='a', action='begin'),
            dict(tx='a', action='write', key='k94', value=579),
            dict(tx='b', action='begin'),
            dict(tx='b', action='read', key='k94'),
            dict(tx='a', action='commit'),
            dict(tx='b', action='read', key='k94'),
        ]
        result = simulate(operations)
        self.assertEqual(result['metrics']['blocked'], 1)
        self.assertEqual(result['events'][-1]['value'], 579)

    def test_case_580(self):
        operations = [
            dict(tx='a', action='begin'),
            dict(tx='a', action='write', key='k95', value=580),
            dict(tx='b', action='begin'),
            dict(tx='b', action='read', key='k95'),
            dict(tx='a', action='rollback'),
            dict(tx='b', action='read', key='k95'),
        ]
        result = simulate(operations)
        self.assertEqual(result['metrics']['blocked'], 1)
        self.assertEqual(result['events'][-1]['value'], None)

    def test_case_581(self):
        operations = [
            dict(tx='a', action='begin'),
            dict(tx='a', action='write', key='k96', value=581),
            dict(tx='b', action='begin'),
            dict(tx='b', action='read', key='k96'),
            dict(tx='a', action='commit'),
            dict(tx='b', action='read', key='k96'),
        ]
        result = simulate(operations)
        self.assertEqual(result['metrics']['blocked'], 1)
        self.assertEqual(result['events'][-1]['value'], 581)

    def test_case_582(self):
        operations = [
            dict(tx='a', action='begin'),
            dict(tx='a', action='write', key='k0', value=582),
            dict(tx='b', action='begin'),
            dict(tx='b', action='read', key='k0'),
            dict(tx='a', action='rollback'),
            dict(tx='b', action='read', key='k0'),
        ]
        result = simulate(operations)
        self.assertEqual(result['metrics']['blocked'], 1)
        self.assertEqual(result['events'][-1]['value'], None)

    def test_case_583(self):
        operations = [
            dict(tx='a', action='begin'),
            dict(tx='a', action='write', key='k1', value=583),
            dict(tx='b', action='begin'),
            dict(tx='b', action='read', key='k1'),
            dict(tx='a', action='commit'),
            dict(tx='b', action='read', key='k1'),
        ]
        result = simulate(operations)
        self.assertEqual(result['metrics']['blocked'], 1)
        self.assertEqual(result['events'][-1]['value'], 583)

    def test_case_584(self):
        operations = [
            dict(tx='a', action='begin'),
            dict(tx='a', action='write', key='k2', value=584),
            dict(tx='b', action='begin'),
            dict(tx='b', action='read', key='k2'),
            dict(tx='a', action='rollback'),
            dict(tx='b', action='read', key='k2'),
        ]
        result = simulate(operations)
        self.assertEqual(result['metrics']['blocked'], 1)
        self.assertEqual(result['events'][-1]['value'], None)

    def test_case_585(self):
        operations = [
            dict(tx='a', action='begin'),
            dict(tx='a', action='write', key='k3', value=585),
            dict(tx='b', action='begin'),
            dict(tx='b', action='read', key='k3'),
            dict(tx='a', action='commit'),
            dict(tx='b', action='read', key='k3'),
        ]
        result = simulate(operations)
        self.assertEqual(result['metrics']['blocked'], 1)
        self.assertEqual(result['events'][-1]['value'], 585)

    def test_case_586(self):
        operations = [
            dict(tx='a', action='begin'),
            dict(tx='a', action='write', key='k4', value=586),
            dict(tx='b', action='begin'),
            dict(tx='b', action='read', key='k4'),
            dict(tx='a', action='rollback'),
            dict(tx='b', action='read', key='k4'),
        ]
        result = simulate(operations)
        self.assertEqual(result['metrics']['blocked'], 1)
        self.assertEqual(result['events'][-1]['value'], None)

    def test_case_587(self):
        operations = [
            dict(tx='a', action='begin'),
            dict(tx='a', action='write', key='k5', value=587),
            dict(tx='b', action='begin'),
            dict(tx='b', action='read', key='k5'),
            dict(tx='a', action='commit'),
            dict(tx='b', action='read', key='k5'),
        ]
        result = simulate(operations)
        self.assertEqual(result['metrics']['blocked'], 1)
        self.assertEqual(result['events'][-1]['value'], 587)

    def test_case_588(self):
        operations = [
            dict(tx='a', action='begin'),
            dict(tx='a', action='write', key='k6', value=588),
            dict(tx='b', action='begin'),
            dict(tx='b', action='read', key='k6'),
            dict(tx='a', action='rollback'),
            dict(tx='b', action='read', key='k6'),
        ]
        result = simulate(operations)
        self.assertEqual(result['metrics']['blocked'], 1)
        self.assertEqual(result['events'][-1]['value'], None)

    def test_case_589(self):
        operations = [
            dict(tx='a', action='begin'),
            dict(tx='a', action='write', key='k7', value=589),
            dict(tx='b', action='begin'),
            dict(tx='b', action='read', key='k7'),
            dict(tx='a', action='commit'),
            dict(tx='b', action='read', key='k7'),
        ]
        result = simulate(operations)
        self.assertEqual(result['metrics']['blocked'], 1)
        self.assertEqual(result['events'][-1]['value'], 589)

    def test_case_590(self):
        operations = [
            dict(tx='a', action='begin'),
            dict(tx='a', action='write', key='k8', value=590),
            dict(tx='b', action='begin'),
            dict(tx='b', action='read', key='k8'),
            dict(tx='a', action='rollback'),
            dict(tx='b', action='read', key='k8'),
        ]
        result = simulate(operations)
        self.assertEqual(result['metrics']['blocked'], 1)
        self.assertEqual(result['events'][-1]['value'], None)

    def test_case_591(self):
        operations = [
            dict(tx='a', action='begin'),
            dict(tx='a', action='write', key='k9', value=591),
            dict(tx='b', action='begin'),
            dict(tx='b', action='read', key='k9'),
            dict(tx='a', action='commit'),
            dict(tx='b', action='read', key='k9'),
        ]
        result = simulate(operations)
        self.assertEqual(result['metrics']['blocked'], 1)
        self.assertEqual(result['events'][-1]['value'], 591)

    def test_case_592(self):
        operations = [
            dict(tx='a', action='begin'),
            dict(tx='a', action='write', key='k10', value=592),
            dict(tx='b', action='begin'),
            dict(tx='b', action='read', key='k10'),
            dict(tx='a', action='rollback'),
            dict(tx='b', action='read', key='k10'),
        ]
        result = simulate(operations)
        self.assertEqual(result['metrics']['blocked'], 1)
        self.assertEqual(result['events'][-1]['value'], None)

    def test_case_593(self):
        operations = [
            dict(tx='a', action='begin'),
            dict(tx='a', action='write', key='k11', value=593),
            dict(tx='b', action='begin'),
            dict(tx='b', action='read', key='k11'),
            dict(tx='a', action='commit'),
            dict(tx='b', action='read', key='k11'),
        ]
        result = simulate(operations)
        self.assertEqual(result['metrics']['blocked'], 1)
        self.assertEqual(result['events'][-1]['value'], 593)

    def test_case_594(self):
        operations = [
            dict(tx='a', action='begin'),
            dict(tx='a', action='write', key='k12', value=594),
            dict(tx='b', action='begin'),
            dict(tx='b', action='read', key='k12'),
            dict(tx='a', action='rollback'),
            dict(tx='b', action='read', key='k12'),
        ]
        result = simulate(operations)
        self.assertEqual(result['metrics']['blocked'], 1)
        self.assertEqual(result['events'][-1]['value'], None)

    def test_case_595(self):
        operations = [
            dict(tx='a', action='begin'),
            dict(tx='a', action='write', key='k13', value=595),
            dict(tx='b', action='begin'),
            dict(tx='b', action='read', key='k13'),
            dict(tx='a', action='commit'),
            dict(tx='b', action='read', key='k13'),
        ]
        result = simulate(operations)
        self.assertEqual(result['metrics']['blocked'], 1)
        self.assertEqual(result['events'][-1]['value'], 595)

    def test_case_596(self):
        operations = [
            dict(tx='a', action='begin'),
            dict(tx='a', action='write', key='k14', value=596),
            dict(tx='b', action='begin'),
            dict(tx='b', action='read', key='k14'),
            dict(tx='a', action='rollback'),
            dict(tx='b', action='read', key='k14'),
        ]
        result = simulate(operations)
        self.assertEqual(result['metrics']['blocked'], 1)
        self.assertEqual(result['events'][-1]['value'], None)

    def test_case_597(self):
        operations = [
            dict(tx='a', action='begin'),
            dict(tx='a', action='write', key='k15', value=597),
            dict(tx='b', action='begin'),
            dict(tx='b', action='read', key='k15'),
            dict(tx='a', action='commit'),
            dict(tx='b', action='read', key='k15'),
        ]
        result = simulate(operations)
        self.assertEqual(result['metrics']['blocked'], 1)
        self.assertEqual(result['events'][-1]['value'], 597)

    def test_case_598(self):
        operations = [
            dict(tx='a', action='begin'),
            dict(tx='a', action='write', key='k16', value=598),
            dict(tx='b', action='begin'),
            dict(tx='b', action='read', key='k16'),
            dict(tx='a', action='rollback'),
            dict(tx='b', action='read', key='k16'),
        ]
        result = simulate(operations)
        self.assertEqual(result['metrics']['blocked'], 1)
        self.assertEqual(result['events'][-1]['value'], None)

    def test_case_599(self):
        operations = [
            dict(tx='a', action='begin'),
            dict(tx='a', action='write', key='k17', value=599),
            dict(tx='b', action='begin'),
            dict(tx='b', action='read', key='k17'),
            dict(tx='a', action='commit'),
            dict(tx='b', action='read', key='k17'),
        ]
        result = simulate(operations)
        self.assertEqual(result['metrics']['blocked'], 1)
        self.assertEqual(result['events'][-1]['value'], 599)

