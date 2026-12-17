import unittest
from engine import simulate

class Benchmarks(unittest.TestCase):
    def test_case_600(self):
        operations = [
            dict(tx='a', action='begin'),
            dict(tx='a', action='write', key='k18', value=600),
            dict(tx='b', action='begin'),
            dict(tx='b', action='read', key='k18'),
            dict(tx='a', action='rollback'),
            dict(tx='b', action='read', key='k18'),
        ]
        result = simulate(operations)
        self.assertEqual(result['metrics']['blocked'], 1)
        self.assertEqual(result['events'][-1]['value'], None)

    def test_case_601(self):
        operations = [
            dict(tx='a', action='begin'),
            dict(tx='a', action='write', key='k19', value=601),
            dict(tx='b', action='begin'),
            dict(tx='b', action='read', key='k19'),
            dict(tx='a', action='commit'),
            dict(tx='b', action='read', key='k19'),
        ]
        result = simulate(operations)
        self.assertEqual(result['metrics']['blocked'], 1)
        self.assertEqual(result['events'][-1]['value'], 601)

    def test_case_602(self):
        operations = [
            dict(tx='a', action='begin'),
            dict(tx='a', action='write', key='k20', value=602),
            dict(tx='b', action='begin'),
            dict(tx='b', action='read', key='k20'),
            dict(tx='a', action='rollback'),
            dict(tx='b', action='read', key='k20'),
        ]
        result = simulate(operations)
        self.assertEqual(result['metrics']['blocked'], 1)
        self.assertEqual(result['events'][-1]['value'], None)

    def test_case_603(self):
        operations = [
            dict(tx='a', action='begin'),
            dict(tx='a', action='write', key='k21', value=603),
            dict(tx='b', action='begin'),
            dict(tx='b', action='read', key='k21'),
            dict(tx='a', action='commit'),
            dict(tx='b', action='read', key='k21'),
        ]
        result = simulate(operations)
        self.assertEqual(result['metrics']['blocked'], 1)
        self.assertEqual(result['events'][-1]['value'], 603)

    def test_case_604(self):
        operations = [
            dict(tx='a', action='begin'),
            dict(tx='a', action='write', key='k22', value=604),
            dict(tx='b', action='begin'),
            dict(tx='b', action='read', key='k22'),
            dict(tx='a', action='rollback'),
            dict(tx='b', action='read', key='k22'),
        ]
        result = simulate(operations)
        self.assertEqual(result['metrics']['blocked'], 1)
        self.assertEqual(result['events'][-1]['value'], None)

    def test_case_605(self):
        operations = [
            dict(tx='a', action='begin'),
            dict(tx='a', action='write', key='k23', value=605),
            dict(tx='b', action='begin'),
            dict(tx='b', action='read', key='k23'),
            dict(tx='a', action='commit'),
            dict(tx='b', action='read', key='k23'),
        ]
        result = simulate(operations)
        self.assertEqual(result['metrics']['blocked'], 1)
        self.assertEqual(result['events'][-1]['value'], 605)

    def test_case_606(self):
        operations = [
            dict(tx='a', action='begin'),
            dict(tx='a', action='write', key='k24', value=606),
            dict(tx='b', action='begin'),
            dict(tx='b', action='read', key='k24'),
            dict(tx='a', action='rollback'),
            dict(tx='b', action='read', key='k24'),
        ]
        result = simulate(operations)
        self.assertEqual(result['metrics']['blocked'], 1)
        self.assertEqual(result['events'][-1]['value'], None)

    def test_case_607(self):
        operations = [
            dict(tx='a', action='begin'),
            dict(tx='a', action='write', key='k25', value=607),
            dict(tx='b', action='begin'),
            dict(tx='b', action='read', key='k25'),
            dict(tx='a', action='commit'),
            dict(tx='b', action='read', key='k25'),
        ]
        result = simulate(operations)
        self.assertEqual(result['metrics']['blocked'], 1)
        self.assertEqual(result['events'][-1]['value'], 607)

    def test_case_608(self):
        operations = [
            dict(tx='a', action='begin'),
            dict(tx='a', action='write', key='k26', value=608),
            dict(tx='b', action='begin'),
            dict(tx='b', action='read', key='k26'),
            dict(tx='a', action='rollback'),
            dict(tx='b', action='read', key='k26'),
        ]
        result = simulate(operations)
        self.assertEqual(result['metrics']['blocked'], 1)
        self.assertEqual(result['events'][-1]['value'], None)

    def test_case_609(self):
        operations = [
            dict(tx='a', action='begin'),
            dict(tx='a', action='write', key='k27', value=609),
            dict(tx='b', action='begin'),
            dict(tx='b', action='read', key='k27'),
            dict(tx='a', action='commit'),
            dict(tx='b', action='read', key='k27'),
        ]
        result = simulate(operations)
        self.assertEqual(result['metrics']['blocked'], 1)
        self.assertEqual(result['events'][-1]['value'], 609)

    def test_case_610(self):
        operations = [
            dict(tx='a', action='begin'),
            dict(tx='a', action='write', key='k28', value=610),
            dict(tx='b', action='begin'),
            dict(tx='b', action='read', key='k28'),
            dict(tx='a', action='rollback'),
            dict(tx='b', action='read', key='k28'),
        ]
        result = simulate(operations)
        self.assertEqual(result['metrics']['blocked'], 1)
        self.assertEqual(result['events'][-1]['value'], None)

    def test_case_611(self):
        operations = [
            dict(tx='a', action='begin'),
            dict(tx='a', action='write', key='k29', value=611),
            dict(tx='b', action='begin'),
            dict(tx='b', action='read', key='k29'),
            dict(tx='a', action='commit'),
            dict(tx='b', action='read', key='k29'),
        ]
        result = simulate(operations)
        self.assertEqual(result['metrics']['blocked'], 1)
        self.assertEqual(result['events'][-1]['value'], 611)

    def test_case_612(self):
        operations = [
            dict(tx='a', action='begin'),
            dict(tx='a', action='write', key='k30', value=612),
            dict(tx='b', action='begin'),
            dict(tx='b', action='read', key='k30'),
            dict(tx='a', action='rollback'),
            dict(tx='b', action='read', key='k30'),
        ]
        result = simulate(operations)
        self.assertEqual(result['metrics']['blocked'], 1)
        self.assertEqual(result['events'][-1]['value'], None)

    def test_case_613(self):
        operations = [
            dict(tx='a', action='begin'),
            dict(tx='a', action='write', key='k31', value=613),
            dict(tx='b', action='begin'),
            dict(tx='b', action='read', key='k31'),
            dict(tx='a', action='commit'),
            dict(tx='b', action='read', key='k31'),
        ]
        result = simulate(operations)
        self.assertEqual(result['metrics']['blocked'], 1)
        self.assertEqual(result['events'][-1]['value'], 613)

    def test_case_614(self):
        operations = [
            dict(tx='a', action='begin'),
            dict(tx='a', action='write', key='k32', value=614),
            dict(tx='b', action='begin'),
            dict(tx='b', action='read', key='k32'),
            dict(tx='a', action='rollback'),
            dict(tx='b', action='read', key='k32'),
        ]
        result = simulate(operations)
        self.assertEqual(result['metrics']['blocked'], 1)
        self.assertEqual(result['events'][-1]['value'], None)

    def test_case_615(self):
        operations = [
            dict(tx='a', action='begin'),
            dict(tx='a', action='write', key='k33', value=615),
            dict(tx='b', action='begin'),
            dict(tx='b', action='read', key='k33'),
            dict(tx='a', action='commit'),
            dict(tx='b', action='read', key='k33'),
        ]
        result = simulate(operations)
        self.assertEqual(result['metrics']['blocked'], 1)
        self.assertEqual(result['events'][-1]['value'], 615)

    def test_case_616(self):
        operations = [
            dict(tx='a', action='begin'),
            dict(tx='a', action='write', key='k34', value=616),
            dict(tx='b', action='begin'),
            dict(tx='b', action='read', key='k34'),
            dict(tx='a', action='rollback'),
            dict(tx='b', action='read', key='k34'),
        ]
        result = simulate(operations)
        self.assertEqual(result['metrics']['blocked'], 1)
        self.assertEqual(result['events'][-1]['value'], None)

    def test_case_617(self):
        operations = [
            dict(tx='a', action='begin'),
            dict(tx='a', action='write', key='k35', value=617),
            dict(tx='b', action='begin'),
            dict(tx='b', action='read', key='k35'),
            dict(tx='a', action='commit'),
            dict(tx='b', action='read', key='k35'),
        ]
        result = simulate(operations)
        self.assertEqual(result['metrics']['blocked'], 1)
        self.assertEqual(result['events'][-1]['value'], 617)

    def test_case_618(self):
        operations = [
            dict(tx='a', action='begin'),
            dict(tx='a', action='write', key='k36', value=618),
            dict(tx='b', action='begin'),
            dict(tx='b', action='read', key='k36'),
            dict(tx='a', action='rollback'),
            dict(tx='b', action='read', key='k36'),
        ]
        result = simulate(operations)
        self.assertEqual(result['metrics']['blocked'], 1)
        self.assertEqual(result['events'][-1]['value'], None)

    def test_case_619(self):
        operations = [
            dict(tx='a', action='begin'),
            dict(tx='a', action='write', key='k37', value=619),
            dict(tx='b', action='begin'),
            dict(tx='b', action='read', key='k37'),
            dict(tx='a', action='commit'),
            dict(tx='b', action='read', key='k37'),
        ]
        result = simulate(operations)
        self.assertEqual(result['metrics']['blocked'], 1)
        self.assertEqual(result['events'][-1]['value'], 619)

    def test_case_620(self):
        operations = [
            dict(tx='a', action='begin'),
            dict(tx='a', action='write', key='k38', value=620),
            dict(tx='b', action='begin'),
            dict(tx='b', action='read', key='k38'),
            dict(tx='a', action='rollback'),
            dict(tx='b', action='read', key='k38'),
        ]
        result = simulate(operations)
        self.assertEqual(result['metrics']['blocked'], 1)
        self.assertEqual(result['events'][-1]['value'], None)

    def test_case_621(self):
        operations = [
            dict(tx='a', action='begin'),
            dict(tx='a', action='write', key='k39', value=621),
            dict(tx='b', action='begin'),
            dict(tx='b', action='read', key='k39'),
            dict(tx='a', action='commit'),
            dict(tx='b', action='read', key='k39'),
        ]
        result = simulate(operations)
        self.assertEqual(result['metrics']['blocked'], 1)
        self.assertEqual(result['events'][-1]['value'], 621)

    def test_case_622(self):
        operations = [
            dict(tx='a', action='begin'),
            dict(tx='a', action='write', key='k40', value=622),
            dict(tx='b', action='begin'),
            dict(tx='b', action='read', key='k40'),
            dict(tx='a', action='rollback'),
            dict(tx='b', action='read', key='k40'),
        ]
        result = simulate(operations)
        self.assertEqual(result['metrics']['blocked'], 1)
        self.assertEqual(result['events'][-1]['value'], None)

    def test_case_623(self):
        operations = [
            dict(tx='a', action='begin'),
            dict(tx='a', action='write', key='k41', value=623),
            dict(tx='b', action='begin'),
            dict(tx='b', action='read', key='k41'),
            dict(tx='a', action='commit'),
            dict(tx='b', action='read', key='k41'),
        ]
        result = simulate(operations)
        self.assertEqual(result['metrics']['blocked'], 1)
        self.assertEqual(result['events'][-1]['value'], 623)

    def test_case_624(self):
        operations = [
            dict(tx='a', action='begin'),
            dict(tx='a', action='write', key='k42', value=624),
            dict(tx='b', action='begin'),
            dict(tx='b', action='read', key='k42'),
            dict(tx='a', action='rollback'),
            dict(tx='b', action='read', key='k42'),
        ]
        result = simulate(operations)
        self.assertEqual(result['metrics']['blocked'], 1)
        self.assertEqual(result['events'][-1]['value'], None)

    def test_case_625(self):
        operations = [
            dict(tx='a', action='begin'),
            dict(tx='a', action='write', key='k43', value=625),
            dict(tx='b', action='begin'),
            dict(tx='b', action='read', key='k43'),
            dict(tx='a', action='commit'),
            dict(tx='b', action='read', key='k43'),
        ]
        result = simulate(operations)
        self.assertEqual(result['metrics']['blocked'], 1)
        self.assertEqual(result['events'][-1]['value'], 625)

    def test_case_626(self):
        operations = [
            dict(tx='a', action='begin'),
            dict(tx='a', action='write', key='k44', value=626),
            dict(tx='b', action='begin'),
            dict(tx='b', action='read', key='k44'),
            dict(tx='a', action='rollback'),
            dict(tx='b', action='read', key='k44'),
        ]
        result = simulate(operations)
        self.assertEqual(result['metrics']['blocked'], 1)
        self.assertEqual(result['events'][-1]['value'], None)

    def test_case_627(self):
        operations = [
            dict(tx='a', action='begin'),
            dict(tx='a', action='write', key='k45', value=627),
            dict(tx='b', action='begin'),
            dict(tx='b', action='read', key='k45'),
            dict(tx='a', action='commit'),
            dict(tx='b', action='read', key='k45'),
        ]
        result = simulate(operations)
        self.assertEqual(result['metrics']['blocked'], 1)
        self.assertEqual(result['events'][-1]['value'], 627)

    def test_case_628(self):
        operations = [
            dict(tx='a', action='begin'),
            dict(tx='a', action='write', key='k46', value=628),
            dict(tx='b', action='begin'),
            dict(tx='b', action='read', key='k46'),
            dict(tx='a', action='rollback'),
            dict(tx='b', action='read', key='k46'),
        ]
        result = simulate(operations)
        self.assertEqual(result['metrics']['blocked'], 1)
        self.assertEqual(result['events'][-1]['value'], None)

    def test_case_629(self):
        operations = [
            dict(tx='a', action='begin'),
            dict(tx='a', action='write', key='k47', value=629),
            dict(tx='b', action='begin'),
            dict(tx='b', action='read', key='k47'),
            dict(tx='a', action='commit'),
            dict(tx='b', action='read', key='k47'),
        ]
        result = simulate(operations)
        self.assertEqual(result['metrics']['blocked'], 1)
        self.assertEqual(result['events'][-1]['value'], 629)

    def test_case_630(self):
        operations = [
            dict(tx='a', action='begin'),
            dict(tx='a', action='write', key='k48', value=630),
            dict(tx='b', action='begin'),
            dict(tx='b', action='read', key='k48'),
            dict(tx='a', action='rollback'),
            dict(tx='b', action='read', key='k48'),
        ]
        result = simulate(operations)
        self.assertEqual(result['metrics']['blocked'], 1)
        self.assertEqual(result['events'][-1]['value'], None)

    def test_case_631(self):
        operations = [
            dict(tx='a', action='begin'),
            dict(tx='a', action='write', key='k49', value=631),
            dict(tx='b', action='begin'),
            dict(tx='b', action='read', key='k49'),
            dict(tx='a', action='commit'),
            dict(tx='b', action='read', key='k49'),
        ]
        result = simulate(operations)
        self.assertEqual(result['metrics']['blocked'], 1)
        self.assertEqual(result['events'][-1]['value'], 631)

    def test_case_632(self):
        operations = [
            dict(tx='a', action='begin'),
            dict(tx='a', action='write', key='k50', value=632),
            dict(tx='b', action='begin'),
            dict(tx='b', action='read', key='k50'),
            dict(tx='a', action='rollback'),
            dict(tx='b', action='read', key='k50'),
        ]
        result = simulate(operations)
        self.assertEqual(result['metrics']['blocked'], 1)
        self.assertEqual(result['events'][-1]['value'], None)

    def test_case_633(self):
        operations = [
            dict(tx='a', action='begin'),
            dict(tx='a', action='write', key='k51', value=633),
            dict(tx='b', action='begin'),
            dict(tx='b', action='read', key='k51'),
            dict(tx='a', action='commit'),
            dict(tx='b', action='read', key='k51'),
        ]
        result = simulate(operations)
        self.assertEqual(result['metrics']['blocked'], 1)
        self.assertEqual(result['events'][-1]['value'], 633)

    def test_case_634(self):
        operations = [
            dict(tx='a', action='begin'),
            dict(tx='a', action='write', key='k52', value=634),
            dict(tx='b', action='begin'),
            dict(tx='b', action='read', key='k52'),
            dict(tx='a', action='rollback'),
            dict(tx='b', action='read', key='k52'),
        ]
        result = simulate(operations)
        self.assertEqual(result['metrics']['blocked'], 1)
        self.assertEqual(result['events'][-1]['value'], None)

    def test_case_635(self):
        operations = [
            dict(tx='a', action='begin'),
            dict(tx='a', action='write', key='k53', value=635),
            dict(tx='b', action='begin'),
            dict(tx='b', action='read', key='k53'),
            dict(tx='a', action='commit'),
            dict(tx='b', action='read', key='k53'),
        ]
        result = simulate(operations)
        self.assertEqual(result['metrics']['blocked'], 1)
        self.assertEqual(result['events'][-1]['value'], 635)

    def test_case_636(self):
        operations = [
            dict(tx='a', action='begin'),
            dict(tx='a', action='write', key='k54', value=636),
            dict(tx='b', action='begin'),
            dict(tx='b', action='read', key='k54'),
            dict(tx='a', action='rollback'),
            dict(tx='b', action='read', key='k54'),
        ]
        result = simulate(operations)
        self.assertEqual(result['metrics']['blocked'], 1)
        self.assertEqual(result['events'][-1]['value'], None)

    def test_case_637(self):
        operations = [
            dict(tx='a', action='begin'),
            dict(tx='a', action='write', key='k55', value=637),
            dict(tx='b', action='begin'),
            dict(tx='b', action='read', key='k55'),
            dict(tx='a', action='commit'),
            dict(tx='b', action='read', key='k55'),
        ]
        result = simulate(operations)
        self.assertEqual(result['metrics']['blocked'], 1)
        self.assertEqual(result['events'][-1]['value'], 637)

    def test_case_638(self):
        operations = [
            dict(tx='a', action='begin'),
            dict(tx='a', action='write', key='k56', value=638),
            dict(tx='b', action='begin'),
            dict(tx='b', action='read', key='k56'),
            dict(tx='a', action='rollback'),
            dict(tx='b', action='read', key='k56'),
        ]
        result = simulate(operations)
        self.assertEqual(result['metrics']['blocked'], 1)
        self.assertEqual(result['events'][-1]['value'], None)

    def test_case_639(self):
        operations = [
            dict(tx='a', action='begin'),
            dict(tx='a', action='write', key='k57', value=639),
            dict(tx='b', action='begin'),
            dict(tx='b', action='read', key='k57'),
            dict(tx='a', action='commit'),
            dict(tx='b', action='read', key='k57'),
        ]
        result = simulate(operations)
        self.assertEqual(result['metrics']['blocked'], 1)
        self.assertEqual(result['events'][-1]['value'], 639)

    def test_case_640(self):
        operations = [
            dict(tx='a', action='begin'),
            dict(tx='a', action='write', key='k58', value=640),
            dict(tx='b', action='begin'),
            dict(tx='b', action='read', key='k58'),
            dict(tx='a', action='rollback'),
            dict(tx='b', action='read', key='k58'),
        ]
        result = simulate(operations)
        self.assertEqual(result['metrics']['blocked'], 1)
        self.assertEqual(result['events'][-1]['value'], None)

    def test_case_641(self):
        operations = [
            dict(tx='a', action='begin'),
            dict(tx='a', action='write', key='k59', value=641),
            dict(tx='b', action='begin'),
            dict(tx='b', action='read', key='k59'),
            dict(tx='a', action='commit'),
            dict(tx='b', action='read', key='k59'),
        ]
        result = simulate(operations)
        self.assertEqual(result['metrics']['blocked'], 1)
        self.assertEqual(result['events'][-1]['value'], 641)

    def test_case_642(self):
        operations = [
            dict(tx='a', action='begin'),
            dict(tx='a', action='write', key='k60', value=642),
            dict(tx='b', action='begin'),
            dict(tx='b', action='read', key='k60'),
            dict(tx='a', action='rollback'),
            dict(tx='b', action='read', key='k60'),
        ]
        result = simulate(operations)
        self.assertEqual(result['metrics']['blocked'], 1)
        self.assertEqual(result['events'][-1]['value'], None)

    def test_case_643(self):
        operations = [
            dict(tx='a', action='begin'),
            dict(tx='a', action='write', key='k61', value=643),
            dict(tx='b', action='begin'),
            dict(tx='b', action='read', key='k61'),
            dict(tx='a', action='commit'),
            dict(tx='b', action='read', key='k61'),
        ]
        result = simulate(operations)
        self.assertEqual(result['metrics']['blocked'], 1)
        self.assertEqual(result['events'][-1]['value'], 643)

    def test_case_644(self):
        operations = [
            dict(tx='a', action='begin'),
            dict(tx='a', action='write', key='k62', value=644),
            dict(tx='b', action='begin'),
            dict(tx='b', action='read', key='k62'),
            dict(tx='a', action='rollback'),
            dict(tx='b', action='read', key='k62'),
        ]
        result = simulate(operations)
        self.assertEqual(result['metrics']['blocked'], 1)
        self.assertEqual(result['events'][-1]['value'], None)

    def test_case_645(self):
        operations = [
            dict(tx='a', action='begin'),
            dict(tx='a', action='write', key='k63', value=645),
            dict(tx='b', action='begin'),
            dict(tx='b', action='read', key='k63'),
            dict(tx='a', action='commit'),
            dict(tx='b', action='read', key='k63'),
        ]
        result = simulate(operations)
        self.assertEqual(result['metrics']['blocked'], 1)
        self.assertEqual(result['events'][-1]['value'], 645)

    def test_case_646(self):
        operations = [
            dict(tx='a', action='begin'),
            dict(tx='a', action='write', key='k64', value=646),
            dict(tx='b', action='begin'),
            dict(tx='b', action='read', key='k64'),
            dict(tx='a', action='rollback'),
            dict(tx='b', action='read', key='k64'),
        ]
        result = simulate(operations)
        self.assertEqual(result['metrics']['blocked'], 1)
        self.assertEqual(result['events'][-1]['value'], None)

    def test_case_647(self):
        operations = [
            dict(tx='a', action='begin'),
            dict(tx='a', action='write', key='k65', value=647),
            dict(tx='b', action='begin'),
            dict(tx='b', action='read', key='k65'),
            dict(tx='a', action='commit'),
            dict(tx='b', action='read', key='k65'),
        ]
        result = simulate(operations)
        self.assertEqual(result['metrics']['blocked'], 1)
        self.assertEqual(result['events'][-1]['value'], 647)

    def test_case_648(self):
        operations = [
            dict(tx='a', action='begin'),
            dict(tx='a', action='write', key='k66', value=648),
            dict(tx='b', action='begin'),
            dict(tx='b', action='read', key='k66'),
            dict(tx='a', action='rollback'),
            dict(tx='b', action='read', key='k66'),
        ]
        result = simulate(operations)
        self.assertEqual(result['metrics']['blocked'], 1)
        self.assertEqual(result['events'][-1]['value'], None)

    def test_case_649(self):
        operations = [
            dict(tx='a', action='begin'),
            dict(tx='a', action='write', key='k67', value=649),
            dict(tx='b', action='begin'),
            dict(tx='b', action='read', key='k67'),
            dict(tx='a', action='commit'),
            dict(tx='b', action='read', key='k67'),
        ]
        result = simulate(operations)
        self.assertEqual(result['metrics']['blocked'], 1)
        self.assertEqual(result['events'][-1]['value'], 649)

    def test_case_650(self):
        operations = [
            dict(tx='a', action='begin'),
            dict(tx='a', action='write', key='k68', value=650),
            dict(tx='b', action='begin'),
            dict(tx='b', action='read', key='k68'),
            dict(tx='a', action='rollback'),
            dict(tx='b', action='read', key='k68'),
        ]
        result = simulate(operations)
        self.assertEqual(result['metrics']['blocked'], 1)
        self.assertEqual(result['events'][-1]['value'], None)

    def test_case_651(self):
        operations = [
            dict(tx='a', action='begin'),
            dict(tx='a', action='write', key='k69', value=651),
            dict(tx='b', action='begin'),
            dict(tx='b', action='read', key='k69'),
            dict(tx='a', action='commit'),
            dict(tx='b', action='read', key='k69'),
        ]
        result = simulate(operations)
        self.assertEqual(result['metrics']['blocked'], 1)
        self.assertEqual(result['events'][-1]['value'], 651)

    def test_case_652(self):
        operations = [
            dict(tx='a', action='begin'),
            dict(tx='a', action='write', key='k70', value=652),
            dict(tx='b', action='begin'),
            dict(tx='b', action='read', key='k70'),
            dict(tx='a', action='rollback'),
            dict(tx='b', action='read', key='k70'),
        ]
        result = simulate(operations)
        self.assertEqual(result['metrics']['blocked'], 1)
        self.assertEqual(result['events'][-1]['value'], None)

    def test_case_653(self):
        operations = [
            dict(tx='a', action='begin'),
            dict(tx='a', action='write', key='k71', value=653),
            dict(tx='b', action='begin'),
            dict(tx='b', action='read', key='k71'),
            dict(tx='a', action='commit'),
            dict(tx='b', action='read', key='k71'),
        ]
        result = simulate(operations)
        self.assertEqual(result['metrics']['blocked'], 1)
        self.assertEqual(result['events'][-1]['value'], 653)

    def test_case_654(self):
        operations = [
            dict(tx='a', action='begin'),
            dict(tx='a', action='write', key='k72', value=654),
            dict(tx='b', action='begin'),
            dict(tx='b', action='read', key='k72'),
            dict(tx='a', action='rollback'),
            dict(tx='b', action='read', key='k72'),
        ]
        result = simulate(operations)
        self.assertEqual(result['metrics']['blocked'], 1)
        self.assertEqual(result['events'][-1]['value'], None)

    def test_case_655(self):
        operations = [
            dict(tx='a', action='begin'),
            dict(tx='a', action='write', key='k73', value=655),
            dict(tx='b', action='begin'),
            dict(tx='b', action='read', key='k73'),
            dict(tx='a', action='commit'),
            dict(tx='b', action='read', key='k73'),
        ]
        result = simulate(operations)
        self.assertEqual(result['metrics']['blocked'], 1)
        self.assertEqual(result['events'][-1]['value'], 655)

    def test_case_656(self):
        operations = [
            dict(tx='a', action='begin'),
            dict(tx='a', action='write', key='k74', value=656),
            dict(tx='b', action='begin'),
            dict(tx='b', action='read', key='k74'),
            dict(tx='a', action='rollback'),
            dict(tx='b', action='read', key='k74'),
        ]
        result = simulate(operations)
        self.assertEqual(result['metrics']['blocked'], 1)
        self.assertEqual(result['events'][-1]['value'], None)

    def test_case_657(self):
        operations = [
            dict(tx='a', action='begin'),
            dict(tx='a', action='write', key='k75', value=657),
            dict(tx='b', action='begin'),
            dict(tx='b', action='read', key='k75'),
            dict(tx='a', action='commit'),
            dict(tx='b', action='read', key='k75'),
        ]
        result = simulate(operations)
        self.assertEqual(result['metrics']['blocked'], 1)
        self.assertEqual(result['events'][-1]['value'], 657)

    def test_case_658(self):
        operations = [
            dict(tx='a', action='begin'),
            dict(tx='a', action='write', key='k76', value=658),
            dict(tx='b', action='begin'),
            dict(tx='b', action='read', key='k76'),
            dict(tx='a', action='rollback'),
            dict(tx='b', action='read', key='k76'),
        ]
        result = simulate(operations)
        self.assertEqual(result['metrics']['blocked'], 1)
        self.assertEqual(result['events'][-1]['value'], None)

    def test_case_659(self):
        operations = [
            dict(tx='a', action='begin'),
            dict(tx='a', action='write', key='k77', value=659),
            dict(tx='b', action='begin'),
            dict(tx='b', action='read', key='k77'),
            dict(tx='a', action='commit'),
            dict(tx='b', action='read', key='k77'),
        ]
        result = simulate(operations)
        self.assertEqual(result['metrics']['blocked'], 1)
        self.assertEqual(result['events'][-1]['value'], 659)

    def test_case_660(self):
        operations = [
            dict(tx='a', action='begin'),
            dict(tx='a', action='write', key='k78', value=660),
            dict(tx='b', action='begin'),
            dict(tx='b', action='read', key='k78'),
            dict(tx='a', action='rollback'),
            dict(tx='b', action='read', key='k78'),
        ]
        result = simulate(operations)
        self.assertEqual(result['metrics']['blocked'], 1)
        self.assertEqual(result['events'][-1]['value'], None)

    def test_case_661(self):
        operations = [
            dict(tx='a', action='begin'),
            dict(tx='a', action='write', key='k79', value=661),
            dict(tx='b', action='begin'),
            dict(tx='b', action='read', key='k79'),
            dict(tx='a', action='commit'),
            dict(tx='b', action='read', key='k79'),
        ]
        result = simulate(operations)
        self.assertEqual(result['metrics']['blocked'], 1)
        self.assertEqual(result['events'][-1]['value'], 661)

    def test_case_662(self):
        operations = [
            dict(tx='a', action='begin'),
            dict(tx='a', action='write', key='k80', value=662),
            dict(tx='b', action='begin'),
            dict(tx='b', action='read', key='k80'),
            dict(tx='a', action='rollback'),
            dict(tx='b', action='read', key='k80'),
        ]
        result = simulate(operations)
        self.assertEqual(result['metrics']['blocked'], 1)
        self.assertEqual(result['events'][-1]['value'], None)

    def test_case_663(self):
        operations = [
            dict(tx='a', action='begin'),
            dict(tx='a', action='write', key='k81', value=663),
            dict(tx='b', action='begin'),
            dict(tx='b', action='read', key='k81'),
            dict(tx='a', action='commit'),
            dict(tx='b', action='read', key='k81'),
        ]
        result = simulate(operations)
        self.assertEqual(result['metrics']['blocked'], 1)
        self.assertEqual(result['events'][-1]['value'], 663)

    def test_case_664(self):
        operations = [
            dict(tx='a', action='begin'),
            dict(tx='a', action='write', key='k82', value=664),
            dict(tx='b', action='begin'),
            dict(tx='b', action='read', key='k82'),
            dict(tx='a', action='rollback'),
            dict(tx='b', action='read', key='k82'),
        ]
        result = simulate(operations)
        self.assertEqual(result['metrics']['blocked'], 1)
        self.assertEqual(result['events'][-1]['value'], None)

    def test_case_665(self):
        operations = [
            dict(tx='a', action='begin'),
            dict(tx='a', action='write', key='k83', value=665),
            dict(tx='b', action='begin'),
            dict(tx='b', action='read', key='k83'),
            dict(tx='a', action='commit'),
            dict(tx='b', action='read', key='k83'),
        ]
        result = simulate(operations)
        self.assertEqual(result['metrics']['blocked'], 1)
        self.assertEqual(result['events'][-1]['value'], 665)

    def test_case_666(self):
        operations = [
            dict(tx='a', action='begin'),
            dict(tx='a', action='write', key='k84', value=666),
            dict(tx='b', action='begin'),
            dict(tx='b', action='read', key='k84'),
            dict(tx='a', action='rollback'),
            dict(tx='b', action='read', key='k84'),
        ]
        result = simulate(operations)
        self.assertEqual(result['metrics']['blocked'], 1)
        self.assertEqual(result['events'][-1]['value'], None)

    def test_case_667(self):
        operations = [
            dict(tx='a', action='begin'),
            dict(tx='a', action='write', key='k85', value=667),
            dict(tx='b', action='begin'),
            dict(tx='b', action='read', key='k85'),
            dict(tx='a', action='commit'),
            dict(tx='b', action='read', key='k85'),
        ]
        result = simulate(operations)
        self.assertEqual(result['metrics']['blocked'], 1)
        self.assertEqual(result['events'][-1]['value'], 667)

    def test_case_668(self):
        operations = [
            dict(tx='a', action='begin'),
            dict(tx='a', action='write', key='k86', value=668),
            dict(tx='b', action='begin'),
            dict(tx='b', action='read', key='k86'),
            dict(tx='a', action='rollback'),
            dict(tx='b', action='read', key='k86'),
        ]
        result = simulate(operations)
        self.assertEqual(result['metrics']['blocked'], 1)
        self.assertEqual(result['events'][-1]['value'], None)

    def test_case_669(self):
        operations = [
            dict(tx='a', action='begin'),
            dict(tx='a', action='write', key='k87', value=669),
            dict(tx='b', action='begin'),
            dict(tx='b', action='read', key='k87'),
            dict(tx='a', action='commit'),
            dict(tx='b', action='read', key='k87'),
        ]
        result = simulate(operations)
        self.assertEqual(result['metrics']['blocked'], 1)
        self.assertEqual(result['events'][-1]['value'], 669)

    def test_case_670(self):
        operations = [
            dict(tx='a', action='begin'),
            dict(tx='a', action='write', key='k88', value=670),
            dict(tx='b', action='begin'),
            dict(tx='b', action='read', key='k88'),
            dict(tx='a', action='rollback'),
            dict(tx='b', action='read', key='k88'),
        ]
        result = simulate(operations)
        self.assertEqual(result['metrics']['blocked'], 1)
        self.assertEqual(result['events'][-1]['value'], None)

    def test_case_671(self):
        operations = [
            dict(tx='a', action='begin'),
            dict(tx='a', action='write', key='k89', value=671),
            dict(tx='b', action='begin'),
            dict(tx='b', action='read', key='k89'),
            dict(tx='a', action='commit'),
            dict(tx='b', action='read', key='k89'),
        ]
        result = simulate(operations)
        self.assertEqual(result['metrics']['blocked'], 1)
        self.assertEqual(result['events'][-1]['value'], 671)

    def test_case_672(self):
        operations = [
            dict(tx='a', action='begin'),
            dict(tx='a', action='write', key='k90', value=672),
            dict(tx='b', action='begin'),
            dict(tx='b', action='read', key='k90'),
            dict(tx='a', action='rollback'),
            dict(tx='b', action='read', key='k90'),
        ]
        result = simulate(operations)
        self.assertEqual(result['metrics']['blocked'], 1)
        self.assertEqual(result['events'][-1]['value'], None)

    def test_case_673(self):
        operations = [
            dict(tx='a', action='begin'),
            dict(tx='a', action='write', key='k91', value=673),
            dict(tx='b', action='begin'),
            dict(tx='b', action='read', key='k91'),
            dict(tx='a', action='commit'),
            dict(tx='b', action='read', key='k91'),
        ]
        result = simulate(operations)
        self.assertEqual(result['metrics']['blocked'], 1)
        self.assertEqual(result['events'][-1]['value'], 673)

    def test_case_674(self):
        operations = [
            dict(tx='a', action='begin'),
            dict(tx='a', action='write', key='k92', value=674),
            dict(tx='b', action='begin'),
            dict(tx='b', action='read', key='k92'),
            dict(tx='a', action='rollback'),
            dict(tx='b', action='read', key='k92'),
        ]
        result = simulate(operations)
        self.assertEqual(result['metrics']['blocked'], 1)
        self.assertEqual(result['events'][-1]['value'], None)

    def test_case_675(self):
        operations = [
            dict(tx='a', action='begin'),
            dict(tx='a', action='write', key='k93', value=675),
            dict(tx='b', action='begin'),
            dict(tx='b', action='read', key='k93'),
            dict(tx='a', action='commit'),
            dict(tx='b', action='read', key='k93'),
        ]
        result = simulate(operations)
        self.assertEqual(result['metrics']['blocked'], 1)
        self.assertEqual(result['events'][-1]['value'], 675)

    def test_case_676(self):
        operations = [
            dict(tx='a', action='begin'),
            dict(tx='a', action='write', key='k94', value=676),
            dict(tx='b', action='begin'),
            dict(tx='b', action='read', key='k94'),
            dict(tx='a', action='rollback'),
            dict(tx='b', action='read', key='k94'),
        ]
        result = simulate(operations)
        self.assertEqual(result['metrics']['blocked'], 1)
        self.assertEqual(result['events'][-1]['value'], None)

    def test_case_677(self):
        operations = [
            dict(tx='a', action='begin'),
            dict(tx='a', action='write', key='k95', value=677),
            dict(tx='b', action='begin'),
            dict(tx='b', action='read', key='k95'),
            dict(tx='a', action='commit'),
            dict(tx='b', action='read', key='k95'),
        ]
        result = simulate(operations)
        self.assertEqual(result['metrics']['blocked'], 1)
        self.assertEqual(result['events'][-1]['value'], 677)

    def test_case_678(self):
        operations = [
            dict(tx='a', action='begin'),
            dict(tx='a', action='write', key='k96', value=678),
            dict(tx='b', action='begin'),
            dict(tx='b', action='read', key='k96'),
            dict(tx='a', action='rollback'),
            dict(tx='b', action='read', key='k96'),
        ]
        result = simulate(operations)
        self.assertEqual(result['metrics']['blocked'], 1)
        self.assertEqual(result['events'][-1]['value'], None)

    def test_case_679(self):
        operations = [
            dict(tx='a', action='begin'),
            dict(tx='a', action='write', key='k0', value=679),
            dict(tx='b', action='begin'),
            dict(tx='b', action='read', key='k0'),
            dict(tx='a', action='commit'),
            dict(tx='b', action='read', key='k0'),
        ]
        result = simulate(operations)
        self.assertEqual(result['metrics']['blocked'], 1)
        self.assertEqual(result['events'][-1]['value'], 679)

    def test_case_680(self):
        operations = [
            dict(tx='a', action='begin'),
            dict(tx='a', action='write', key='k1', value=680),
            dict(tx='b', action='begin'),
            dict(tx='b', action='read', key='k1'),
            dict(tx='a', action='rollback'),
            dict(tx='b', action='read', key='k1'),
        ]
        result = simulate(operations)
        self.assertEqual(result['metrics']['blocked'], 1)
        self.assertEqual(result['events'][-1]['value'], None)

    def test_case_681(self):
        operations = [
            dict(tx='a', action='begin'),
            dict(tx='a', action='write', key='k2', value=681),
            dict(tx='b', action='begin'),
            dict(tx='b', action='read', key='k2'),
            dict(tx='a', action='commit'),
            dict(tx='b', action='read', key='k2'),
        ]
        result = simulate(operations)
        self.assertEqual(result['metrics']['blocked'], 1)
        self.assertEqual(result['events'][-1]['value'], 681)

    def test_case_682(self):
        operations = [
            dict(tx='a', action='begin'),
            dict(tx='a', action='write', key='k3', value=682),
            dict(tx='b', action='begin'),
            dict(tx='b', action='read', key='k3'),
            dict(tx='a', action='rollback'),
            dict(tx='b', action='read', key='k3'),
        ]
        result = simulate(operations)
        self.assertEqual(result['metrics']['blocked'], 1)
        self.assertEqual(result['events'][-1]['value'], None)

    def test_case_683(self):
        operations = [
            dict(tx='a', action='begin'),
            dict(tx='a', action='write', key='k4', value=683),
            dict(tx='b', action='begin'),
            dict(tx='b', action='read', key='k4'),
            dict(tx='a', action='commit'),
            dict(tx='b', action='read', key='k4'),
        ]
        result = simulate(operations)
        self.assertEqual(result['metrics']['blocked'], 1)
        self.assertEqual(result['events'][-1]['value'], 683)

    def test_case_684(self):
        operations = [
            dict(tx='a', action='begin'),
            dict(tx='a', action='write', key='k5', value=684),
            dict(tx='b', action='begin'),
            dict(tx='b', action='read', key='k5'),
            dict(tx='a', action='rollback'),
            dict(tx='b', action='read', key='k5'),
        ]
        result = simulate(operations)
        self.assertEqual(result['metrics']['blocked'], 1)
        self.assertEqual(result['events'][-1]['value'], None)

    def test_case_685(self):
        operations = [
            dict(tx='a', action='begin'),
            dict(tx='a', action='write', key='k6', value=685),
            dict(tx='b', action='begin'),
            dict(tx='b', action='read', key='k6'),
            dict(tx='a', action='commit'),
            dict(tx='b', action='read', key='k6'),
        ]
        result = simulate(operations)
        self.assertEqual(result['metrics']['blocked'], 1)
        self.assertEqual(result['events'][-1]['value'], 685)

    def test_case_686(self):
        operations = [
            dict(tx='a', action='begin'),
            dict(tx='a', action='write', key='k7', value=686),
            dict(tx='b', action='begin'),
            dict(tx='b', action='read', key='k7'),
            dict(tx='a', action='rollback'),
            dict(tx='b', action='read', key='k7'),
        ]
        result = simulate(operations)
        self.assertEqual(result['metrics']['blocked'], 1)
        self.assertEqual(result['events'][-1]['value'], None)

    def test_case_687(self):
        operations = [
            dict(tx='a', action='begin'),
            dict(tx='a', action='write', key='k8', value=687),
            dict(tx='b', action='begin'),
            dict(tx='b', action='read', key='k8'),
            dict(tx='a', action='commit'),
            dict(tx='b', action='read', key='k8'),
        ]
        result = simulate(operations)
        self.assertEqual(result['metrics']['blocked'], 1)
        self.assertEqual(result['events'][-1]['value'], 687)

    def test_case_688(self):
        operations = [
            dict(tx='a', action='begin'),
            dict(tx='a', action='write', key='k9', value=688),
            dict(tx='b', action='begin'),
            dict(tx='b', action='read', key='k9'),
            dict(tx='a', action='rollback'),
            dict(tx='b', action='read', key='k9'),
        ]
        result = simulate(operations)
        self.assertEqual(result['metrics']['blocked'], 1)
        self.assertEqual(result['events'][-1]['value'], None)

    def test_case_689(self):
        operations = [
            dict(tx='a', action='begin'),
            dict(tx='a', action='write', key='k10', value=689),
            dict(tx='b', action='begin'),
            dict(tx='b', action='read', key='k10'),
            dict(tx='a', action='commit'),
            dict(tx='b', action='read', key='k10'),
        ]
        result = simulate(operations)
        self.assertEqual(result['metrics']['blocked'], 1)
        self.assertEqual(result['events'][-1]['value'], 689)

    def test_case_690(self):
        operations = [
            dict(tx='a', action='begin'),
            dict(tx='a', action='write', key='k11', value=690),
            dict(tx='b', action='begin'),
            dict(tx='b', action='read', key='k11'),
            dict(tx='a', action='rollback'),
            dict(tx='b', action='read', key='k11'),
        ]
        result = simulate(operations)
        self.assertEqual(result['metrics']['blocked'], 1)
        self.assertEqual(result['events'][-1]['value'], None)

    def test_case_691(self):
        operations = [
            dict(tx='a', action='begin'),
            dict(tx='a', action='write', key='k12', value=691),
            dict(tx='b', action='begin'),
            dict(tx='b', action='read', key='k12'),
            dict(tx='a', action='commit'),
            dict(tx='b', action='read', key='k12'),
        ]
        result = simulate(operations)
        self.assertEqual(result['metrics']['blocked'], 1)
        self.assertEqual(result['events'][-1]['value'], 691)

    def test_case_692(self):
        operations = [
            dict(tx='a', action='begin'),
            dict(tx='a', action='write', key='k13', value=692),
            dict(tx='b', action='begin'),
            dict(tx='b', action='read', key='k13'),
            dict(tx='a', action='rollback'),
            dict(tx='b', action='read', key='k13'),
        ]
        result = simulate(operations)
        self.assertEqual(result['metrics']['blocked'], 1)
        self.assertEqual(result['events'][-1]['value'], None)

    def test_case_693(self):
        operations = [
            dict(tx='a', action='begin'),
            dict(tx='a', action='write', key='k14', value=693),
            dict(tx='b', action='begin'),
            dict(tx='b', action='read', key='k14'),
            dict(tx='a', action='commit'),
            dict(tx='b', action='read', key='k14'),
        ]
        result = simulate(operations)
        self.assertEqual(result['metrics']['blocked'], 1)
        self.assertEqual(result['events'][-1]['value'], 693)

    def test_case_694(self):
        operations = [
            dict(tx='a', action='begin'),
            dict(tx='a', action='write', key='k15', value=694),
            dict(tx='b', action='begin'),
            dict(tx='b', action='read', key='k15'),
            dict(tx='a', action='rollback'),
            dict(tx='b', action='read', key='k15'),
        ]
        result = simulate(operations)
        self.assertEqual(result['metrics']['blocked'], 1)
        self.assertEqual(result['events'][-1]['value'], None)

    def test_case_695(self):
        operations = [
            dict(tx='a', action='begin'),
            dict(tx='a', action='write', key='k16', value=695),
            dict(tx='b', action='begin'),
            dict(tx='b', action='read', key='k16'),
            dict(tx='a', action='commit'),
            dict(tx='b', action='read', key='k16'),
        ]
        result = simulate(operations)
        self.assertEqual(result['metrics']['blocked'], 1)
        self.assertEqual(result['events'][-1]['value'], 695)

    def test_case_696(self):
        operations = [
            dict(tx='a', action='begin'),
            dict(tx='a', action='write', key='k17', value=696),
            dict(tx='b', action='begin'),
            dict(tx='b', action='read', key='k17'),
            dict(tx='a', action='rollback'),
            dict(tx='b', action='read', key='k17'),
        ]
        result = simulate(operations)
        self.assertEqual(result['metrics']['blocked'], 1)
        self.assertEqual(result['events'][-1]['value'], None)

    def test_case_697(self):
        operations = [
            dict(tx='a', action='begin'),
            dict(tx='a', action='write', key='k18', value=697),
            dict(tx='b', action='begin'),
            dict(tx='b', action='read', key='k18'),
            dict(tx='a', action='commit'),
            dict(tx='b', action='read', key='k18'),
        ]
        result = simulate(operations)
        self.assertEqual(result['metrics']['blocked'], 1)
        self.assertEqual(result['events'][-1]['value'], 697)

    def test_case_698(self):
        operations = [
            dict(tx='a', action='begin'),
            dict(tx='a', action='write', key='k19', value=698),
            dict(tx='b', action='begin'),
            dict(tx='b', action='read', key='k19'),
            dict(tx='a', action='rollback'),
            dict(tx='b', action='read', key='k19'),
        ]
        result = simulate(operations)
        self.assertEqual(result['metrics']['blocked'], 1)
        self.assertEqual(result['events'][-1]['value'], None)

    def test_case_699(self):
        operations = [
            dict(tx='a', action='begin'),
            dict(tx='a', action='write', key='k20', value=699),
            dict(tx='b', action='begin'),
            dict(tx='b', action='read', key='k20'),
            dict(tx='a', action='commit'),
            dict(tx='b', action='read', key='k20'),
        ]
        result = simulate(operations)
        self.assertEqual(result['metrics']['blocked'], 1)
        self.assertEqual(result['events'][-1]['value'], 699)

    def test_case_700(self):
        operations = [
            dict(tx='a', action='begin'),
            dict(tx='a', action='write', key='k21', value=700),
            dict(tx='b', action='begin'),
            dict(tx='b', action='read', key='k21'),
            dict(tx='a', action='rollback'),
            dict(tx='b', action='read', key='k21'),
        ]
        result = simulate(operations)
        self.assertEqual(result['metrics']['blocked'], 1)
        self.assertEqual(result['events'][-1]['value'], None)

    def test_case_701(self):
        operations = [
            dict(tx='a', action='begin'),
            dict(tx='a', action='write', key='k22', value=701),
            dict(tx='b', action='begin'),
            dict(tx='b', action='read', key='k22'),
            dict(tx='a', action='commit'),
            dict(tx='b', action='read', key='k22'),
        ]
        result = simulate(operations)
        self.assertEqual(result['metrics']['blocked'], 1)
        self.assertEqual(result['events'][-1]['value'], 701)

    def test_case_702(self):
        operations = [
            dict(tx='a', action='begin'),
            dict(tx='a', action='write', key='k23', value=702),
            dict(tx='b', action='begin'),
            dict(tx='b', action='read', key='k23'),
            dict(tx='a', action='rollback'),
            dict(tx='b', action='read', key='k23'),
        ]
        result = simulate(operations)
        self.assertEqual(result['metrics']['blocked'], 1)
        self.assertEqual(result['events'][-1]['value'], None)

    def test_case_703(self):
        operations = [
            dict(tx='a', action='begin'),
            dict(tx='a', action='write', key='k24', value=703),
            dict(tx='b', action='begin'),
            dict(tx='b', action='read', key='k24'),
            dict(tx='a', action='commit'),
            dict(tx='b', action='read', key='k24'),
        ]
        result = simulate(operations)
        self.assertEqual(result['metrics']['blocked'], 1)
        self.assertEqual(result['events'][-1]['value'], 703)

    def test_case_704(self):
        operations = [
            dict(tx='a', action='begin'),
            dict(tx='a', action='write', key='k25', value=704),
            dict(tx='b', action='begin'),
            dict(tx='b', action='read', key='k25'),
            dict(tx='a', action='rollback'),
            dict(tx='b', action='read', key='k25'),
        ]
        result = simulate(operations)
        self.assertEqual(result['metrics']['blocked'], 1)
        self.assertEqual(result['events'][-1]['value'], None)

    def test_case_705(self):
        operations = [
            dict(tx='a', action='begin'),
            dict(tx='a', action='write', key='k26', value=705),
            dict(tx='b', action='begin'),
            dict(tx='b', action='read', key='k26'),
            dict(tx='a', action='commit'),
            dict(tx='b', action='read', key='k26'),
        ]
        result = simulate(operations)
        self.assertEqual(result['metrics']['blocked'], 1)
        self.assertEqual(result['events'][-1]['value'], 705)

    def test_case_706(self):
        operations = [
            dict(tx='a', action='begin'),
            dict(tx='a', action='write', key='k27', value=706),
            dict(tx='b', action='begin'),
            dict(tx='b', action='read', key='k27'),
            dict(tx='a', action='rollback'),
            dict(tx='b', action='read', key='k27'),
        ]
        result = simulate(operations)
        self.assertEqual(result['metrics']['blocked'], 1)
        self.assertEqual(result['events'][-1]['value'], None)

    def test_case_707(self):
        operations = [
            dict(tx='a', action='begin'),
            dict(tx='a', action='write', key='k28', value=707),
            dict(tx='b', action='begin'),
            dict(tx='b', action='read', key='k28'),
            dict(tx='a', action='commit'),
            dict(tx='b', action='read', key='k28'),
        ]
        result = simulate(operations)
        self.assertEqual(result['metrics']['blocked'], 1)
        self.assertEqual(result['events'][-1]['value'], 707)

    def test_case_708(self):
        operations = [
            dict(tx='a', action='begin'),
            dict(tx='a', action='write', key='k29', value=708),
            dict(tx='b', action='begin'),
            dict(tx='b', action='read', key='k29'),
            dict(tx='a', action='rollback'),
            dict(tx='b', action='read', key='k29'),
        ]
        result = simulate(operations)
        self.assertEqual(result['metrics']['blocked'], 1)
        self.assertEqual(result['events'][-1]['value'], None)

    def test_case_709(self):
        operations = [
            dict(tx='a', action='begin'),
            dict(tx='a', action='write', key='k30', value=709),
            dict(tx='b', action='begin'),
            dict(tx='b', action='read', key='k30'),
            dict(tx='a', action='commit'),
            dict(tx='b', action='read', key='k30'),
        ]
        result = simulate(operations)
        self.assertEqual(result['metrics']['blocked'], 1)
        self.assertEqual(result['events'][-1]['value'], 709)

    def test_case_710(self):
        operations = [
            dict(tx='a', action='begin'),
            dict(tx='a', action='write', key='k31', value=710),
            dict(tx='b', action='begin'),
            dict(tx='b', action='read', key='k31'),
            dict(tx='a', action='rollback'),
            dict(tx='b', action='read', key='k31'),
        ]
        result = simulate(operations)
        self.assertEqual(result['metrics']['blocked'], 1)
        self.assertEqual(result['events'][-1]['value'], None)

    def test_case_711(self):
        operations = [
            dict(tx='a', action='begin'),
            dict(tx='a', action='write', key='k32', value=711),
            dict(tx='b', action='begin'),
            dict(tx='b', action='read', key='k32'),
            dict(tx='a', action='commit'),
            dict(tx='b', action='read', key='k32'),
        ]
        result = simulate(operations)
        self.assertEqual(result['metrics']['blocked'], 1)
        self.assertEqual(result['events'][-1]['value'], 711)

    def test_case_712(self):
        operations = [
            dict(tx='a', action='begin'),
            dict(tx='a', action='write', key='k33', value=712),
            dict(tx='b', action='begin'),
            dict(tx='b', action='read', key='k33'),
            dict(tx='a', action='rollback'),
            dict(tx='b', action='read', key='k33'),
        ]
        result = simulate(operations)
        self.assertEqual(result['metrics']['blocked'], 1)
        self.assertEqual(result['events'][-1]['value'], None)

    def test_case_713(self):
        operations = [
            dict(tx='a', action='begin'),
            dict(tx='a', action='write', key='k34', value=713),
            dict(tx='b', action='begin'),
            dict(tx='b', action='read', key='k34'),
            dict(tx='a', action='commit'),
            dict(tx='b', action='read', key='k34'),
        ]
        result = simulate(operations)
        self.assertEqual(result['metrics']['blocked'], 1)
        self.assertEqual(result['events'][-1]['value'], 713)

    def test_case_714(self):
        operations = [
            dict(tx='a', action='begin'),
            dict(tx='a', action='write', key='k35', value=714),
            dict(tx='b', action='begin'),
            dict(tx='b', action='read', key='k35'),
            dict(tx='a', action='rollback'),
            dict(tx='b', action='read', key='k35'),
        ]
        result = simulate(operations)
        self.assertEqual(result['metrics']['blocked'], 1)
        self.assertEqual(result['events'][-1]['value'], None)

    def test_case_715(self):
        operations = [
            dict(tx='a', action='begin'),
            dict(tx='a', action='write', key='k36', value=715),
            dict(tx='b', action='begin'),
            dict(tx='b', action='read', key='k36'),
            dict(tx='a', action='commit'),
            dict(tx='b', action='read', key='k36'),
        ]
        result = simulate(operations)
        self.assertEqual(result['metrics']['blocked'], 1)
        self.assertEqual(result['events'][-1]['value'], 715)

    def test_case_716(self):
        operations = [
            dict(tx='a', action='begin'),
            dict(tx='a', action='write', key='k37', value=716),
            dict(tx='b', action='begin'),
            dict(tx='b', action='read', key='k37'),
            dict(tx='a', action='rollback'),
            dict(tx='b', action='read', key='k37'),
        ]
        result = simulate(operations)
        self.assertEqual(result['metrics']['blocked'], 1)
        self.assertEqual(result['events'][-1]['value'], None)

    def test_case_717(self):
        operations = [
            dict(tx='a', action='begin'),
            dict(tx='a', action='write', key='k38', value=717),
            dict(tx='b', action='begin'),
            dict(tx='b', action='read', key='k38'),
            dict(tx='a', action='commit'),
            dict(tx='b', action='read', key='k38'),
        ]
        result = simulate(operations)
        self.assertEqual(result['metrics']['blocked'], 1)
        self.assertEqual(result['events'][-1]['value'], 717)

    def test_case_718(self):
        operations = [
            dict(tx='a', action='begin'),
            dict(tx='a', action='write', key='k39', value=718),
            dict(tx='b', action='begin'),
            dict(tx='b', action='read', key='k39'),
            dict(tx='a', action='rollback'),
            dict(tx='b', action='read', key='k39'),
        ]
        result = simulate(operations)
        self.assertEqual(result['metrics']['blocked'], 1)
        self.assertEqual(result['events'][-1]['value'], None)

    def test_case_719(self):
        operations = [
            dict(tx='a', action='begin'),
            dict(tx='a', action='write', key='k40', value=719),
            dict(tx='b', action='begin'),
            dict(tx='b', action='read', key='k40'),
            dict(tx='a', action='commit'),
            dict(tx='b', action='read', key='k40'),
        ]
        result = simulate(operations)
        self.assertEqual(result['metrics']['blocked'], 1)
        self.assertEqual(result['events'][-1]['value'], 719)

    def test_case_720(self):
        operations = [
            dict(tx='a', action='begin'),
            dict(tx='a', action='write', key='k41', value=720),
            dict(tx='b', action='begin'),
            dict(tx='b', action='read', key='k41'),
            dict(tx='a', action='rollback'),
            dict(tx='b', action='read', key='k41'),
        ]
        result = simulate(operations)
        self.assertEqual(result['metrics']['blocked'], 1)
        self.assertEqual(result['events'][-1]['value'], None)

    def test_case_721(self):
        operations = [
            dict(tx='a', action='begin'),
            dict(tx='a', action='write', key='k42', value=721),
            dict(tx='b', action='begin'),
            dict(tx='b', action='read', key='k42'),
            dict(tx='a', action='commit'),
            dict(tx='b', action='read', key='k42'),
        ]
        result = simulate(operations)
        self.assertEqual(result['metrics']['blocked'], 1)
        self.assertEqual(result['events'][-1]['value'], 721)

    def test_case_722(self):
        operations = [
            dict(tx='a', action='begin'),
            dict(tx='a', action='write', key='k43', value=722),
            dict(tx='b', action='begin'),
            dict(tx='b', action='read', key='k43'),
            dict(tx='a', action='rollback'),
            dict(tx='b', action='read', key='k43'),
        ]
        result = simulate(operations)
        self.assertEqual(result['metrics']['blocked'], 1)
        self.assertEqual(result['events'][-1]['value'], None)

    def test_case_723(self):
        operations = [
            dict(tx='a', action='begin'),
            dict(tx='a', action='write', key='k44', value=723),
            dict(tx='b', action='begin'),
            dict(tx='b', action='read', key='k44'),
            dict(tx='a', action='commit'),
            dict(tx='b', action='read', key='k44'),
        ]
        result = simulate(operations)
        self.assertEqual(result['metrics']['blocked'], 1)
        self.assertEqual(result['events'][-1]['value'], 723)

    def test_case_724(self):
        operations = [
            dict(tx='a', action='begin'),
            dict(tx='a', action='write', key='k45', value=724),
            dict(tx='b', action='begin'),
            dict(tx='b', action='read', key='k45'),
            dict(tx='a', action='rollback'),
            dict(tx='b', action='read', key='k45'),
        ]
        result = simulate(operations)
        self.assertEqual(result['metrics']['blocked'], 1)
        self.assertEqual(result['events'][-1]['value'], None)

    def test_case_725(self):
        operations = [
            dict(tx='a', action='begin'),
            dict(tx='a', action='write', key='k46', value=725),
            dict(tx='b', action='begin'),
            dict(tx='b', action='read', key='k46'),
            dict(tx='a', action='commit'),
            dict(tx='b', action='read', key='k46'),
        ]
        result = simulate(operations)
        self.assertEqual(result['metrics']['blocked'], 1)
        self.assertEqual(result['events'][-1]['value'], 725)

    def test_case_726(self):
        operations = [
            dict(tx='a', action='begin'),
            dict(tx='a', action='write', key='k47', value=726),
            dict(tx='b', action='begin'),
            dict(tx='b', action='read', key='k47'),
            dict(tx='a', action='rollback'),
            dict(tx='b', action='read', key='k47'),
        ]
        result = simulate(operations)
        self.assertEqual(result['metrics']['blocked'], 1)
        self.assertEqual(result['events'][-1]['value'], None)

    def test_case_727(self):
        operations = [
            dict(tx='a', action='begin'),
            dict(tx='a', action='write', key='k48', value=727),
            dict(tx='b', action='begin'),
            dict(tx='b', action='read', key='k48'),
            dict(tx='a', action='commit'),
            dict(tx='b', action='read', key='k48'),
        ]
        result = simulate(operations)
        self.assertEqual(result['metrics']['blocked'], 1)
        self.assertEqual(result['events'][-1]['value'], 727)

    def test_case_728(self):
        operations = [
            dict(tx='a', action='begin'),
            dict(tx='a', action='write', key='k49', value=728),
            dict(tx='b', action='begin'),
            dict(tx='b', action='read', key='k49'),
            dict(tx='a', action='rollback'),
            dict(tx='b', action='read', key='k49'),
        ]
        result = simulate(operations)
        self.assertEqual(result['metrics']['blocked'], 1)
        self.assertEqual(result['events'][-1]['value'], None)

    def test_case_729(self):
        operations = [
            dict(tx='a', action='begin'),
            dict(tx='a', action='write', key='k50', value=729),
            dict(tx='b', action='begin'),
            dict(tx='b', action='read', key='k50'),
            dict(tx='a', action='commit'),
            dict(tx='b', action='read', key='k50'),
        ]
        result = simulate(operations)
        self.assertEqual(result['metrics']['blocked'], 1)
        self.assertEqual(result['events'][-1]['value'], 729)

    def test_case_730(self):
        operations = [
            dict(tx='a', action='begin'),
            dict(tx='a', action='write', key='k51', value=730),
            dict(tx='b', action='begin'),
            dict(tx='b', action='read', key='k51'),
            dict(tx='a', action='rollback'),
            dict(tx='b', action='read', key='k51'),
        ]
        result = simulate(operations)
        self.assertEqual(result['metrics']['blocked'], 1)
        self.assertEqual(result['events'][-1]['value'], None)

    def test_case_731(self):
        operations = [
            dict(tx='a', action='begin'),
            dict(tx='a', action='write', key='k52', value=731),
            dict(tx='b', action='begin'),
            dict(tx='b', action='read', key='k52'),
            dict(tx='a', action='commit'),
            dict(tx='b', action='read', key='k52'),
        ]
        result = simulate(operations)
        self.assertEqual(result['metrics']['blocked'], 1)
        self.assertEqual(result['events'][-1]['value'], 731)

    def test_case_732(self):
        operations = [
            dict(tx='a', action='begin'),
            dict(tx='a', action='write', key='k53', value=732),
            dict(tx='b', action='begin'),
            dict(tx='b', action='read', key='k53'),
            dict(tx='a', action='rollback'),
            dict(tx='b', action='read', key='k53'),
        ]
        result = simulate(operations)
        self.assertEqual(result['metrics']['blocked'], 1)
        self.assertEqual(result['events'][-1]['value'], None)

    def test_case_733(self):
        operations = [
            dict(tx='a', action='begin'),
            dict(tx='a', action='write', key='k54', value=733),
            dict(tx='b', action='begin'),
            dict(tx='b', action='read', key='k54'),
            dict(tx='a', action='commit'),
            dict(tx='b', action='read', key='k54'),
        ]
        result = simulate(operations)
        self.assertEqual(result['metrics']['blocked'], 1)
        self.assertEqual(result['events'][-1]['value'], 733)

    def test_case_734(self):
        operations = [
            dict(tx='a', action='begin'),
            dict(tx='a', action='write', key='k55', value=734),
            dict(tx='b', action='begin'),
            dict(tx='b', action='read', key='k55'),
            dict(tx='a', action='rollback'),
            dict(tx='b', action='read', key='k55'),
        ]
        result = simulate(operations)
        self.assertEqual(result['metrics']['blocked'], 1)
        self.assertEqual(result['events'][-1]['value'], None)

    def test_case_735(self):
        operations = [
            dict(tx='a', action='begin'),
            dict(tx='a', action='write', key='k56', value=735),
            dict(tx='b', action='begin'),
            dict(tx='b', action='read', key='k56'),
            dict(tx='a', action='commit'),
            dict(tx='b', action='read', key='k56'),
        ]
        result = simulate(operations)
        self.assertEqual(result['metrics']['blocked'], 1)
        self.assertEqual(result['events'][-1]['value'], 735)

    def test_case_736(self):
        operations = [
            dict(tx='a', action='begin'),
            dict(tx='a', action='write', key='k57', value=736),
            dict(tx='b', action='begin'),
            dict(tx='b', action='read', key='k57'),
            dict(tx='a', action='rollback'),
            dict(tx='b', action='read', key='k57'),
        ]
        result = simulate(operations)
        self.assertEqual(result['metrics']['blocked'], 1)
        self.assertEqual(result['events'][-1]['value'], None)

    def test_case_737(self):
        operations = [
            dict(tx='a', action='begin'),
            dict(tx='a', action='write', key='k58', value=737),
            dict(tx='b', action='begin'),
            dict(tx='b', action='read', key='k58'),
            dict(tx='a', action='commit'),
            dict(tx='b', action='read', key='k58'),
        ]
        result = simulate(operations)
        self.assertEqual(result['metrics']['blocked'], 1)
        self.assertEqual(result['events'][-1]['value'], 737)

    def test_case_738(self):
        operations = [
            dict(tx='a', action='begin'),
            dict(tx='a', action='write', key='k59', value=738),
            dict(tx='b', action='begin'),
            dict(tx='b', action='read', key='k59'),
            dict(tx='a', action='rollback'),
            dict(tx='b', action='read', key='k59'),
        ]
        result = simulate(operations)
        self.assertEqual(result['metrics']['blocked'], 1)
        self.assertEqual(result['events'][-1]['value'], None)

    def test_case_739(self):
        operations = [
            dict(tx='a', action='begin'),
            dict(tx='a', action='write', key='k60', value=739),
            dict(tx='b', action='begin'),
            dict(tx='b', action='read', key='k60'),
            dict(tx='a', action='commit'),
            dict(tx='b', action='read', key='k60'),
        ]
        result = simulate(operations)
        self.assertEqual(result['metrics']['blocked'], 1)
        self.assertEqual(result['events'][-1]['value'], 739)

    def test_case_740(self):
        operations = [
            dict(tx='a', action='begin'),
            dict(tx='a', action='write', key='k61', value=740),
            dict(tx='b', action='begin'),
            dict(tx='b', action='read', key='k61'),
            dict(tx='a', action='rollback'),
            dict(tx='b', action='read', key='k61'),
        ]
        result = simulate(operations)
        self.assertEqual(result['metrics']['blocked'], 1)
        self.assertEqual(result['events'][-1]['value'], None)

    def test_case_741(self):
        operations = [
            dict(tx='a', action='begin'),
            dict(tx='a', action='write', key='k62', value=741),
            dict(tx='b', action='begin'),
            dict(tx='b', action='read', key='k62'),
            dict(tx='a', action='commit'),
            dict(tx='b', action='read', key='k62'),
        ]
        result = simulate(operations)
        self.assertEqual(result['metrics']['blocked'], 1)
        self.assertEqual(result['events'][-1]['value'], 741)

    def test_case_742(self):
        operations = [
            dict(tx='a', action='begin'),
            dict(tx='a', action='write', key='k63', value=742),
            dict(tx='b', action='begin'),
            dict(tx='b', action='read', key='k63'),
            dict(tx='a', action='rollback'),
            dict(tx='b', action='read', key='k63'),
        ]
        result = simulate(operations)
        self.assertEqual(result['metrics']['blocked'], 1)
        self.assertEqual(result['events'][-1]['value'], None)

    def test_case_743(self):
        operations = [
            dict(tx='a', action='begin'),
            dict(tx='a', action='write', key='k64', value=743),
            dict(tx='b', action='begin'),
            dict(tx='b', action='read', key='k64'),
            dict(tx='a', action='commit'),
            dict(tx='b', action='read', key='k64'),
        ]
        result = simulate(operations)
        self.assertEqual(result['metrics']['blocked'], 1)
        self.assertEqual(result['events'][-1]['value'], 743)

    def test_case_744(self):
        operations = [
            dict(tx='a', action='begin'),
            dict(tx='a', action='write', key='k65', value=744),
            dict(tx='b', action='begin'),
            dict(tx='b', action='read', key='k65'),
            dict(tx='a', action='rollback'),
            dict(tx='b', action='read', key='k65'),
        ]
        result = simulate(operations)
        self.assertEqual(result['metrics']['blocked'], 1)
        self.assertEqual(result['events'][-1]['value'], None)

    def test_case_745(self):
        operations = [
            dict(tx='a', action='begin'),
            dict(tx='a', action='write', key='k66', value=745),
            dict(tx='b', action='begin'),
            dict(tx='b', action='read', key='k66'),
            dict(tx='a', action='commit'),
            dict(tx='b', action='read', key='k66'),
        ]
        result = simulate(operations)
        self.assertEqual(result['metrics']['blocked'], 1)
        self.assertEqual(result['events'][-1]['value'], 745)

    def test_case_746(self):
        operations = [
            dict(tx='a', action='begin'),
            dict(tx='a', action='write', key='k67', value=746),
            dict(tx='b', action='begin'),
            dict(tx='b', action='read', key='k67'),
            dict(tx='a', action='rollback'),
            dict(tx='b', action='read', key='k67'),
        ]
        result = simulate(operations)
        self.assertEqual(result['metrics']['blocked'], 1)
        self.assertEqual(result['events'][-1]['value'], None)

    def test_case_747(self):
        operations = [
            dict(tx='a', action='begin'),
            dict(tx='a', action='write', key='k68', value=747),
            dict(tx='b', action='begin'),
            dict(tx='b', action='read', key='k68'),
            dict(tx='a', action='commit'),
            dict(tx='b', action='read', key='k68'),
        ]
        result = simulate(operations)
        self.assertEqual(result['metrics']['blocked'], 1)
        self.assertEqual(result['events'][-1]['value'], 747)

    def test_case_748(self):
        operations = [
            dict(tx='a', action='begin'),
            dict(tx='a', action='write', key='k69', value=748),
            dict(tx='b', action='begin'),
            dict(tx='b', action='read', key='k69'),
            dict(tx='a', action='rollback'),
            dict(tx='b', action='read', key='k69'),
        ]
        result = simulate(operations)
        self.assertEqual(result['metrics']['blocked'], 1)
        self.assertEqual(result['events'][-1]['value'], None)

    def test_case_749(self):
        operations = [
            dict(tx='a', action='begin'),
            dict(tx='a', action='write', key='k70', value=749),
            dict(tx='b', action='begin'),
            dict(tx='b', action='read', key='k70'),
            dict(tx='a', action='commit'),
            dict(tx='b', action='read', key='k70'),
        ]
        result = simulate(operations)
        self.assertEqual(result['metrics']['blocked'], 1)
        self.assertEqual(result['events'][-1]['value'], 749)

    def test_case_750(self):
        operations = [
            dict(tx='a', action='begin'),
            dict(tx='a', action='write', key='k71', value=750),
            dict(tx='b', action='begin'),
            dict(tx='b', action='read', key='k71'),
            dict(tx='a', action='rollback'),
            dict(tx='b', action='read', key='k71'),
        ]
        result = simulate(operations)
        self.assertEqual(result['metrics']['blocked'], 1)
        self.assertEqual(result['events'][-1]['value'], None)

    def test_case_751(self):
        operations = [
            dict(tx='a', action='begin'),
            dict(tx='a', action='write', key='k72', value=751),
            dict(tx='b', action='begin'),
            dict(tx='b', action='read', key='k72'),
            dict(tx='a', action='commit'),
            dict(tx='b', action='read', key='k72'),
        ]
        result = simulate(operations)
        self.assertEqual(result['metrics']['blocked'], 1)
        self.assertEqual(result['events'][-1]['value'], 751)

    def test_case_752(self):
        operations = [
            dict(tx='a', action='begin'),
            dict(tx='a', action='write', key='k73', value=752),
            dict(tx='b', action='begin'),
            dict(tx='b', action='read', key='k73'),
            dict(tx='a', action='rollback'),
            dict(tx='b', action='read', key='k73'),
        ]
        result = simulate(operations)
        self.assertEqual(result['metrics']['blocked'], 1)
        self.assertEqual(result['events'][-1]['value'], None)

    def test_case_753(self):
        operations = [
            dict(tx='a', action='begin'),
            dict(tx='a', action='write', key='k74', value=753),
            dict(tx='b', action='begin'),
            dict(tx='b', action='read', key='k74'),
            dict(tx='a', action='commit'),
            dict(tx='b', action='read', key='k74'),
        ]
        result = simulate(operations)
        self.assertEqual(result['metrics']['blocked'], 1)
        self.assertEqual(result['events'][-1]['value'], 753)

    def test_case_754(self):
        operations = [
            dict(tx='a', action='begin'),
            dict(tx='a', action='write', key='k75', value=754),
            dict(tx='b', action='begin'),
            dict(tx='b', action='read', key='k75'),
            dict(tx='a', action='rollback'),
            dict(tx='b', action='read', key='k75'),
        ]
        result = simulate(operations)
        self.assertEqual(result['metrics']['blocked'], 1)
        self.assertEqual(result['events'][-1]['value'], None)

    def test_case_755(self):
        operations = [
            dict(tx='a', action='begin'),
            dict(tx='a', action='write', key='k76', value=755),
            dict(tx='b', action='begin'),
            dict(tx='b', action='read', key='k76'),
            dict(tx='a', action='commit'),
            dict(tx='b', action='read', key='k76'),
        ]
        result = simulate(operations)
        self.assertEqual(result['metrics']['blocked'], 1)
        self.assertEqual(result['events'][-1]['value'], 755)

    def test_case_756(self):
        operations = [
            dict(tx='a', action='begin'),
            dict(tx='a', action='write', key='k77', value=756),
            dict(tx='b', action='begin'),
            dict(tx='b', action='read', key='k77'),
            dict(tx='a', action='rollback'),
            dict(tx='b', action='read', key='k77'),
        ]
        result = simulate(operations)
        self.assertEqual(result['metrics']['blocked'], 1)
        self.assertEqual(result['events'][-1]['value'], None)

    def test_case_757(self):
        operations = [
            dict(tx='a', action='begin'),
            dict(tx='a', action='write', key='k78', value=757),
            dict(tx='b', action='begin'),
            dict(tx='b', action='read', key='k78'),
            dict(tx='a', action='commit'),
            dict(tx='b', action='read', key='k78'),
        ]
        result = simulate(operations)
        self.assertEqual(result['metrics']['blocked'], 1)
        self.assertEqual(result['events'][-1]['value'], 757)

    def test_case_758(self):
        operations = [
            dict(tx='a', action='begin'),
            dict(tx='a', action='write', key='k79', value=758),
            dict(tx='b', action='begin'),
            dict(tx='b', action='read', key='k79'),
            dict(tx='a', action='rollback'),
            dict(tx='b', action='read', key='k79'),
        ]
        result = simulate(operations)
        self.assertEqual(result['metrics']['blocked'], 1)
        self.assertEqual(result['events'][-1]['value'], None)

    def test_case_759(self):
        operations = [
            dict(tx='a', action='begin'),
            dict(tx='a', action='write', key='k80', value=759),
            dict(tx='b', action='begin'),
            dict(tx='b', action='read', key='k80'),
            dict(tx='a', action='commit'),
            dict(tx='b', action='read', key='k80'),
        ]
        result = simulate(operations)
        self.assertEqual(result['metrics']['blocked'], 1)
        self.assertEqual(result['events'][-1]['value'], 759)

    def test_case_760(self):
        operations = [
            dict(tx='a', action='begin'),
            dict(tx='a', action='write', key='k81', value=760),
            dict(tx='b', action='begin'),
            dict(tx='b', action='read', key='k81'),
            dict(tx='a', action='rollback'),
            dict(tx='b', action='read', key='k81'),
        ]
        result = simulate(operations)
        self.assertEqual(result['metrics']['blocked'], 1)
        self.assertEqual(result['events'][-1]['value'], None)

    def test_case_761(self):
        operations = [
            dict(tx='a', action='begin'),
            dict(tx='a', action='write', key='k82', value=761),
            dict(tx='b', action='begin'),
            dict(tx='b', action='read', key='k82'),
            dict(tx='a', action='commit'),
            dict(tx='b', action='read', key='k82'),
        ]
        result = simulate(operations)
        self.assertEqual(result['metrics']['blocked'], 1)
        self.assertEqual(result['events'][-1]['value'], 761)

    def test_case_762(self):
        operations = [
            dict(tx='a', action='begin'),
            dict(tx='a', action='write', key='k83', value=762),
            dict(tx='b', action='begin'),
            dict(tx='b', action='read', key='k83'),
            dict(tx='a', action='rollback'),
            dict(tx='b', action='read', key='k83'),
        ]
        result = simulate(operations)
        self.assertEqual(result['metrics']['blocked'], 1)
        self.assertEqual(result['events'][-1]['value'], None)

    def test_case_763(self):
        operations = [
            dict(tx='a', action='begin'),
            dict(tx='a', action='write', key='k84', value=763),
            dict(tx='b', action='begin'),
            dict(tx='b', action='read', key='k84'),
            dict(tx='a', action='commit'),
            dict(tx='b', action='read', key='k84'),
        ]
        result = simulate(operations)
        self.assertEqual(result['metrics']['blocked'], 1)
        self.assertEqual(result['events'][-1]['value'], 763)

    def test_case_764(self):
        operations = [
            dict(tx='a', action='begin'),
            dict(tx='a', action='write', key='k85', value=764),
            dict(tx='b', action='begin'),
            dict(tx='b', action='read', key='k85'),
            dict(tx='a', action='rollback'),
            dict(tx='b', action='read', key='k85'),
        ]
        result = simulate(operations)
        self.assertEqual(result['metrics']['blocked'], 1)
        self.assertEqual(result['events'][-1]['value'], None)

    def test_case_765(self):
        operations = [
            dict(tx='a', action='begin'),
            dict(tx='a', action='write', key='k86', value=765),
            dict(tx='b', action='begin'),
            dict(tx='b', action='read', key='k86'),
            dict(tx='a', action='commit'),
            dict(tx='b', action='read', key='k86'),
        ]
        result = simulate(operations)
        self.assertEqual(result['metrics']['blocked'], 1)
        self.assertEqual(result['events'][-1]['value'], 765)

    def test_case_766(self):
        operations = [
            dict(tx='a', action='begin'),
            dict(tx='a', action='write', key='k87', value=766),
            dict(tx='b', action='begin'),
            dict(tx='b', action='read', key='k87'),
            dict(tx='a', action='rollback'),
            dict(tx='b', action='read', key='k87'),
        ]
        result = simulate(operations)
        self.assertEqual(result['metrics']['blocked'], 1)
        self.assertEqual(result['events'][-1]['value'], None)

    def test_case_767(self):
        operations = [
            dict(tx='a', action='begin'),
            dict(tx='a', action='write', key='k88', value=767),
            dict(tx='b', action='begin'),
            dict(tx='b', action='read', key='k88'),
            dict(tx='a', action='commit'),
            dict(tx='b', action='read', key='k88'),
        ]
        result = simulate(operations)
        self.assertEqual(result['metrics']['blocked'], 1)
        self.assertEqual(result['events'][-1]['value'], 767)

    def test_case_768(self):
        operations = [
            dict(tx='a', action='begin'),
            dict(tx='a', action='write', key='k89', value=768),
            dict(tx='b', action='begin'),
            dict(tx='b', action='read', key='k89'),
            dict(tx='a', action='rollback'),
            dict(tx='b', action='read', key='k89'),
        ]
        result = simulate(operations)
        self.assertEqual(result['metrics']['blocked'], 1)
        self.assertEqual(result['events'][-1]['value'], None)

    def test_case_769(self):
        operations = [
            dict(tx='a', action='begin'),
            dict(tx='a', action='write', key='k90', value=769),
            dict(tx='b', action='begin'),
            dict(tx='b', action='read', key='k90'),
            dict(tx='a', action='commit'),
            dict(tx='b', action='read', key='k90'),
        ]
        result = simulate(operations)
        self.assertEqual(result['metrics']['blocked'], 1)
        self.assertEqual(result['events'][-1]['value'], 769)

    def test_case_770(self):
        operations = [
            dict(tx='a', action='begin'),
            dict(tx='a', action='write', key='k91', value=770),
            dict(tx='b', action='begin'),
            dict(tx='b', action='read', key='k91'),
            dict(tx='a', action='rollback'),
            dict(tx='b', action='read', key='k91'),
        ]
        result = simulate(operations)
        self.assertEqual(result['metrics']['blocked'], 1)
        self.assertEqual(result['events'][-1]['value'], None)

    def test_case_771(self):
        operations = [
            dict(tx='a', action='begin'),
            dict(tx='a', action='write', key='k92', value=771),
            dict(tx='b', action='begin'),
            dict(tx='b', action='read', key='k92'),
            dict(tx='a', action='commit'),
            dict(tx='b', action='read', key='k92'),
        ]
        result = simulate(operations)
        self.assertEqual(result['metrics']['blocked'], 1)
        self.assertEqual(result['events'][-1]['value'], 771)

    def test_case_772(self):
        operations = [
            dict(tx='a', action='begin'),
            dict(tx='a', action='write', key='k93', value=772),
            dict(tx='b', action='begin'),
            dict(tx='b', action='read', key='k93'),
            dict(tx='a', action='rollback'),
            dict(tx='b', action='read', key='k93'),
        ]
        result = simulate(operations)
        self.assertEqual(result['metrics']['blocked'], 1)
        self.assertEqual(result['events'][-1]['value'], None)

    def test_case_773(self):
        operations = [
            dict(tx='a', action='begin'),
            dict(tx='a', action='write', key='k94', value=773),
            dict(tx='b', action='begin'),
            dict(tx='b', action='read', key='k94'),
            dict(tx='a', action='commit'),
            dict(tx='b', action='read', key='k94'),
        ]
        result = simulate(operations)
        self.assertEqual(result['metrics']['blocked'], 1)
        self.assertEqual(result['events'][-1]['value'], 773)

    def test_case_774(self):
        operations = [
            dict(tx='a', action='begin'),
            dict(tx='a', action='write', key='k95', value=774),
            dict(tx='b', action='begin'),
            dict(tx='b', action='read', key='k95'),
            dict(tx='a', action='rollback'),
            dict(tx='b', action='read', key='k95'),
        ]
        result = simulate(operations)
        self.assertEqual(result['metrics']['blocked'], 1)
        self.assertEqual(result['events'][-1]['value'], None)

    def test_case_775(self):
        operations = [
            dict(tx='a', action='begin'),
            dict(tx='a', action='write', key='k96', value=775),
            dict(tx='b', action='begin'),
            dict(tx='b', action='read', key='k96'),
            dict(tx='a', action='commit'),
            dict(tx='b', action='read', key='k96'),
        ]
        result = simulate(operations)
        self.assertEqual(result['metrics']['blocked'], 1)
        self.assertEqual(result['events'][-1]['value'], 775)

    def test_case_776(self):
        operations = [
            dict(tx='a', action='begin'),
            dict(tx='a', action='write', key='k0', value=776),
            dict(tx='b', action='begin'),
            dict(tx='b', action='read', key='k0'),
            dict(tx='a', action='rollback'),
            dict(tx='b', action='read', key='k0'),
        ]
        result = simulate(operations)
        self.assertEqual(result['metrics']['blocked'], 1)
        self.assertEqual(result['events'][-1]['value'], None)

    def test_case_777(self):
        operations = [
            dict(tx='a', action='begin'),
            dict(tx='a', action='write', key='k1', value=777),
            dict(tx='b', action='begin'),
            dict(tx='b', action='read', key='k1'),
            dict(tx='a', action='commit'),
            dict(tx='b', action='read', key='k1'),
        ]
        result = simulate(operations)
        self.assertEqual(result['metrics']['blocked'], 1)
        self.assertEqual(result['events'][-1]['value'], 777)

    def test_case_778(self):
        operations = [
            dict(tx='a', action='begin'),
            dict(tx='a', action='write', key='k2', value=778),
            dict(tx='b', action='begin'),
            dict(tx='b', action='read', key='k2'),
            dict(tx='a', action='rollback'),
            dict(tx='b', action='read', key='k2'),
        ]
        result = simulate(operations)
        self.assertEqual(result['metrics']['blocked'], 1)
        self.assertEqual(result['events'][-1]['value'], None)

    def test_case_779(self):
        operations = [
            dict(tx='a', action='begin'),
            dict(tx='a', action='write', key='k3', value=779),
            dict(tx='b', action='begin'),
            dict(tx='b', action='read', key='k3'),
            dict(tx='a', action='commit'),
            dict(tx='b', action='read', key='k3'),
        ]
        result = simulate(operations)
        self.assertEqual(result['metrics']['blocked'], 1)
        self.assertEqual(result['events'][-1]['value'], 779)

    def test_case_780(self):
        operations = [
            dict(tx='a', action='begin'),
            dict(tx='a', action='write', key='k4', value=780),
            dict(tx='b', action='begin'),
            dict(tx='b', action='read', key='k4'),
            dict(tx='a', action='rollback'),
            dict(tx='b', action='read', key='k4'),
        ]
        result = simulate(operations)
        self.assertEqual(result['metrics']['blocked'], 1)
        self.assertEqual(result['events'][-1]['value'], None)

    def test_case_781(self):
        operations = [
            dict(tx='a', action='begin'),
            dict(tx='a', action='write', key='k5', value=781),
            dict(tx='b', action='begin'),
            dict(tx='b', action='read', key='k5'),
            dict(tx='a', action='commit'),
            dict(tx='b', action='read', key='k5'),
        ]
        result = simulate(operations)
        self.assertEqual(result['metrics']['blocked'], 1)
        self.assertEqual(result['events'][-1]['value'], 781)

    def test_case_782(self):
        operations = [
            dict(tx='a', action='begin'),
            dict(tx='a', action='write', key='k6', value=782),
            dict(tx='b', action='begin'),
            dict(tx='b', action='read', key='k6'),
            dict(tx='a', action='rollback'),
            dict(tx='b', action='read', key='k6'),
        ]
        result = simulate(operations)
        self.assertEqual(result['metrics']['blocked'], 1)
        self.assertEqual(result['events'][-1]['value'], None)

    def test_case_783(self):
        operations = [
            dict(tx='a', action='begin'),
            dict(tx='a', action='write', key='k7', value=783),
            dict(tx='b', action='begin'),
            dict(tx='b', action='read', key='k7'),
            dict(tx='a', action='commit'),
            dict(tx='b', action='read', key='k7'),
        ]
        result = simulate(operations)
        self.assertEqual(result['metrics']['blocked'], 1)
        self.assertEqual(result['events'][-1]['value'], 783)

    def test_case_784(self):
        operations = [
            dict(tx='a', action='begin'),
            dict(tx='a', action='write', key='k8', value=784),
            dict(tx='b', action='begin'),
            dict(tx='b', action='read', key='k8'),
            dict(tx='a', action='rollback'),
            dict(tx='b', action='read', key='k8'),
        ]
        result = simulate(operations)
        self.assertEqual(result['metrics']['blocked'], 1)
        self.assertEqual(result['events'][-1]['value'], None)

    def test_case_785(self):
        operations = [
            dict(tx='a', action='begin'),
            dict(tx='a', action='write', key='k9', value=785),
            dict(tx='b', action='begin'),
            dict(tx='b', action='read', key='k9'),
            dict(tx='a', action='commit'),
            dict(tx='b', action='read', key='k9'),
        ]
        result = simulate(operations)
        self.assertEqual(result['metrics']['blocked'], 1)
        self.assertEqual(result['events'][-1]['value'], 785)

    def test_case_786(self):
        operations = [
            dict(tx='a', action='begin'),
            dict(tx='a', action='write', key='k10', value=786),
            dict(tx='b', action='begin'),
            dict(tx='b', action='read', key='k10'),
            dict(tx='a', action='rollback'),
            dict(tx='b', action='read', key='k10'),
        ]
        result = simulate(operations)
        self.assertEqual(result['metrics']['blocked'], 1)
        self.assertEqual(result['events'][-1]['value'], None)

    def test_case_787(self):
        operations = [
            dict(tx='a', action='begin'),
            dict(tx='a', action='write', key='k11', value=787),
            dict(tx='b', action='begin'),
            dict(tx='b', action='read', key='k11'),
            dict(tx='a', action='commit'),
            dict(tx='b', action='read', key='k11'),
        ]
        result = simulate(operations)
        self.assertEqual(result['metrics']['blocked'], 1)
        self.assertEqual(result['events'][-1]['value'], 787)

    def test_case_788(self):
        operations = [
            dict(tx='a', action='begin'),
            dict(tx='a', action='write', key='k12', value=788),
            dict(tx='b', action='begin'),
            dict(tx='b', action='read', key='k12'),
            dict(tx='a', action='rollback'),
            dict(tx='b', action='read', key='k12'),
        ]
        result = simulate(operations)
        self.assertEqual(result['metrics']['blocked'], 1)
        self.assertEqual(result['events'][-1]['value'], None)

    def test_case_789(self):
        operations = [
            dict(tx='a', action='begin'),
            dict(tx='a', action='write', key='k13', value=789),
            dict(tx='b', action='begin'),
            dict(tx='b', action='read', key='k13'),
            dict(tx='a', action='commit'),
            dict(tx='b', action='read', key='k13'),
        ]
        result = simulate(operations)
        self.assertEqual(result['metrics']['blocked'], 1)
        self.assertEqual(result['events'][-1]['value'], 789)

    def test_case_790(self):
        operations = [
            dict(tx='a', action='begin'),
            dict(tx='a', action='write', key='k14', value=790),
            dict(tx='b', action='begin'),
            dict(tx='b', action='read', key='k14'),
            dict(tx='a', action='rollback'),
            dict(tx='b', action='read', key='k14'),
        ]
        result = simulate(operations)
        self.assertEqual(result['metrics']['blocked'], 1)
        self.assertEqual(result['events'][-1]['value'], None)

    def test_case_791(self):
        operations = [
            dict(tx='a', action='begin'),
            dict(tx='a', action='write', key='k15', value=791),
            dict(tx='b', action='begin'),
            dict(tx='b', action='read', key='k15'),
            dict(tx='a', action='commit'),
            dict(tx='b', action='read', key='k15'),
        ]
        result = simulate(operations)
        self.assertEqual(result['metrics']['blocked'], 1)
        self.assertEqual(result['events'][-1]['value'], 791)

    def test_case_792(self):
        operations = [
            dict(tx='a', action='begin'),
            dict(tx='a', action='write', key='k16', value=792),
            dict(tx='b', action='begin'),
            dict(tx='b', action='read', key='k16'),
            dict(tx='a', action='rollback'),
            dict(tx='b', action='read', key='k16'),
        ]
        result = simulate(operations)
        self.assertEqual(result['metrics']['blocked'], 1)
        self.assertEqual(result['events'][-1]['value'], None)

    def test_case_793(self):
        operations = [
            dict(tx='a', action='begin'),
            dict(tx='a', action='write', key='k17', value=793),
            dict(tx='b', action='begin'),
            dict(tx='b', action='read', key='k17'),
            dict(tx='a', action='commit'),
            dict(tx='b', action='read', key='k17'),
        ]
        result = simulate(operations)
        self.assertEqual(result['metrics']['blocked'], 1)
        self.assertEqual(result['events'][-1]['value'], 793)

    def test_case_794(self):
        operations = [
            dict(tx='a', action='begin'),
            dict(tx='a', action='write', key='k18', value=794),
            dict(tx='b', action='begin'),
            dict(tx='b', action='read', key='k18'),
            dict(tx='a', action='rollback'),
            dict(tx='b', action='read', key='k18'),
        ]
        result = simulate(operations)
        self.assertEqual(result['metrics']['blocked'], 1)
        self.assertEqual(result['events'][-1]['value'], None)

    def test_case_795(self):
        operations = [
            dict(tx='a', action='begin'),
            dict(tx='a', action='write', key='k19', value=795),
            dict(tx='b', action='begin'),
            dict(tx='b', action='read', key='k19'),
            dict(tx='a', action='commit'),
            dict(tx='b', action='read', key='k19'),
        ]
        result = simulate(operations)
        self.assertEqual(result['metrics']['blocked'], 1)
        self.assertEqual(result['events'][-1]['value'], 795)

    def test_case_796(self):
        operations = [
            dict(tx='a', action='begin'),
            dict(tx='a', action='write', key='k20', value=796),
            dict(tx='b', action='begin'),
            dict(tx='b', action='read', key='k20'),
            dict(tx='a', action='rollback'),
            dict(tx='b', action='read', key='k20'),
        ]
        result = simulate(operations)
        self.assertEqual(result['metrics']['blocked'], 1)
        self.assertEqual(result['events'][-1]['value'], None)

    def test_case_797(self):
        operations = [
            dict(tx='a', action='begin'),
            dict(tx='a', action='write', key='k21', value=797),
            dict(tx='b', action='begin'),
            dict(tx='b', action='read', key='k21'),
            dict(tx='a', action='commit'),
            dict(tx='b', action='read', key='k21'),
        ]
        result = simulate(operations)
        self.assertEqual(result['metrics']['blocked'], 1)
        self.assertEqual(result['events'][-1]['value'], 797)

    def test_case_798(self):
        operations = [
            dict(tx='a', action='begin'),
            dict(tx='a', action='write', key='k22', value=798),
            dict(tx='b', action='begin'),
            dict(tx='b', action='read', key='k22'),
            dict(tx='a', action='rollback'),
            dict(tx='b', action='read', key='k22'),
        ]
        result = simulate(operations)
        self.assertEqual(result['metrics']['blocked'], 1)
        self.assertEqual(result['events'][-1]['value'], None)

    def test_case_799(self):
        operations = [
            dict(tx='a', action='begin'),
            dict(tx='a', action='write', key='k23', value=799),
            dict(tx='b', action='begin'),
            dict(tx='b', action='read', key='k23'),
            dict(tx='a', action='commit'),
            dict(tx='b', action='read', key='k23'),
        ]
        result = simulate(operations)
        self.assertEqual(result['metrics']['blocked'], 1)
        self.assertEqual(result['events'][-1]['value'], 799)

