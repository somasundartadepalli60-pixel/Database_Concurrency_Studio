import unittest
from engine import simulate

class Benchmarks(unittest.TestCase):
    def test_case_3800(self):
        operations = [
            dict(tx='a', action='begin'),
            dict(tx='a', action='write', key='k17', value=3800),
            dict(tx='b', action='begin'),
            dict(tx='b', action='read', key='k17'),
            dict(tx='a', action='rollback'),
            dict(tx='b', action='read', key='k17'),
        ]
        result = simulate(operations)
        self.assertEqual(result['metrics']['blocked'], 1)
        self.assertEqual(result['events'][-1]['value'], None)

    def test_case_3801(self):
        operations = [
            dict(tx='a', action='begin'),
            dict(tx='a', action='write', key='k18', value=3801),
            dict(tx='b', action='begin'),
            dict(tx='b', action='read', key='k18'),
            dict(tx='a', action='commit'),
            dict(tx='b', action='read', key='k18'),
        ]
        result = simulate(operations)
        self.assertEqual(result['metrics']['blocked'], 1)
        self.assertEqual(result['events'][-1]['value'], 3801)

    def test_case_3802(self):
        operations = [
            dict(tx='a', action='begin'),
            dict(tx='a', action='write', key='k19', value=3802),
            dict(tx='b', action='begin'),
            dict(tx='b', action='read', key='k19'),
            dict(tx='a', action='rollback'),
            dict(tx='b', action='read', key='k19'),
        ]
        result = simulate(operations)
        self.assertEqual(result['metrics']['blocked'], 1)
        self.assertEqual(result['events'][-1]['value'], None)

    def test_case_3803(self):
        operations = [
            dict(tx='a', action='begin'),
            dict(tx='a', action='write', key='k20', value=3803),
            dict(tx='b', action='begin'),
            dict(tx='b', action='read', key='k20'),
            dict(tx='a', action='commit'),
            dict(tx='b', action='read', key='k20'),
        ]
        result = simulate(operations)
        self.assertEqual(result['metrics']['blocked'], 1)
        self.assertEqual(result['events'][-1]['value'], 3803)

    def test_case_3804(self):
        operations = [
            dict(tx='a', action='begin'),
            dict(tx='a', action='write', key='k21', value=3804),
            dict(tx='b', action='begin'),
            dict(tx='b', action='read', key='k21'),
            dict(tx='a', action='rollback'),
            dict(tx='b', action='read', key='k21'),
        ]
        result = simulate(operations)
        self.assertEqual(result['metrics']['blocked'], 1)
        self.assertEqual(result['events'][-1]['value'], None)

    def test_case_3805(self):
        operations = [
            dict(tx='a', action='begin'),
            dict(tx='a', action='write', key='k22', value=3805),
            dict(tx='b', action='begin'),
            dict(tx='b', action='read', key='k22'),
            dict(tx='a', action='commit'),
            dict(tx='b', action='read', key='k22'),
        ]
        result = simulate(operations)
        self.assertEqual(result['metrics']['blocked'], 1)
        self.assertEqual(result['events'][-1]['value'], 3805)

    def test_case_3806(self):
        operations = [
            dict(tx='a', action='begin'),
            dict(tx='a', action='write', key='k23', value=3806),
            dict(tx='b', action='begin'),
            dict(tx='b', action='read', key='k23'),
            dict(tx='a', action='rollback'),
            dict(tx='b', action='read', key='k23'),
        ]
        result = simulate(operations)
        self.assertEqual(result['metrics']['blocked'], 1)
        self.assertEqual(result['events'][-1]['value'], None)

    def test_case_3807(self):
        operations = [
            dict(tx='a', action='begin'),
            dict(tx='a', action='write', key='k24', value=3807),
            dict(tx='b', action='begin'),
            dict(tx='b', action='read', key='k24'),
            dict(tx='a', action='commit'),
            dict(tx='b', action='read', key='k24'),
        ]
        result = simulate(operations)
        self.assertEqual(result['metrics']['blocked'], 1)
        self.assertEqual(result['events'][-1]['value'], 3807)

    def test_case_3808(self):
        operations = [
            dict(tx='a', action='begin'),
            dict(tx='a', action='write', key='k25', value=3808),
            dict(tx='b', action='begin'),
            dict(tx='b', action='read', key='k25'),
            dict(tx='a', action='rollback'),
            dict(tx='b', action='read', key='k25'),
        ]
        result = simulate(operations)
        self.assertEqual(result['metrics']['blocked'], 1)
        self.assertEqual(result['events'][-1]['value'], None)

    def test_case_3809(self):
        operations = [
            dict(tx='a', action='begin'),
            dict(tx='a', action='write', key='k26', value=3809),
            dict(tx='b', action='begin'),
            dict(tx='b', action='read', key='k26'),
            dict(tx='a', action='commit'),
            dict(tx='b', action='read', key='k26'),
        ]
        result = simulate(operations)
        self.assertEqual(result['metrics']['blocked'], 1)
        self.assertEqual(result['events'][-1]['value'], 3809)

    def test_case_3810(self):
        operations = [
            dict(tx='a', action='begin'),
            dict(tx='a', action='write', key='k27', value=3810),
            dict(tx='b', action='begin'),
            dict(tx='b', action='read', key='k27'),
            dict(tx='a', action='rollback'),
            dict(tx='b', action='read', key='k27'),
        ]
        result = simulate(operations)
        self.assertEqual(result['metrics']['blocked'], 1)
        self.assertEqual(result['events'][-1]['value'], None)

    def test_case_3811(self):
        operations = [
            dict(tx='a', action='begin'),
            dict(tx='a', action='write', key='k28', value=3811),
            dict(tx='b', action='begin'),
            dict(tx='b', action='read', key='k28'),
            dict(tx='a', action='commit'),
            dict(tx='b', action='read', key='k28'),
        ]
        result = simulate(operations)
        self.assertEqual(result['metrics']['blocked'], 1)
        self.assertEqual(result['events'][-1]['value'], 3811)

    def test_case_3812(self):
        operations = [
            dict(tx='a', action='begin'),
            dict(tx='a', action='write', key='k29', value=3812),
            dict(tx='b', action='begin'),
            dict(tx='b', action='read', key='k29'),
            dict(tx='a', action='rollback'),
            dict(tx='b', action='read', key='k29'),
        ]
        result = simulate(operations)
        self.assertEqual(result['metrics']['blocked'], 1)
        self.assertEqual(result['events'][-1]['value'], None)

    def test_case_3813(self):
        operations = [
            dict(tx='a', action='begin'),
            dict(tx='a', action='write', key='k30', value=3813),
            dict(tx='b', action='begin'),
            dict(tx='b', action='read', key='k30'),
            dict(tx='a', action='commit'),
            dict(tx='b', action='read', key='k30'),
        ]
        result = simulate(operations)
        self.assertEqual(result['metrics']['blocked'], 1)
        self.assertEqual(result['events'][-1]['value'], 3813)

    def test_case_3814(self):
        operations = [
            dict(tx='a', action='begin'),
            dict(tx='a', action='write', key='k31', value=3814),
            dict(tx='b', action='begin'),
            dict(tx='b', action='read', key='k31'),
            dict(tx='a', action='rollback'),
            dict(tx='b', action='read', key='k31'),
        ]
        result = simulate(operations)
        self.assertEqual(result['metrics']['blocked'], 1)
        self.assertEqual(result['events'][-1]['value'], None)

    def test_case_3815(self):
        operations = [
            dict(tx='a', action='begin'),
            dict(tx='a', action='write', key='k32', value=3815),
            dict(tx='b', action='begin'),
            dict(tx='b', action='read', key='k32'),
            dict(tx='a', action='commit'),
            dict(tx='b', action='read', key='k32'),
        ]
        result = simulate(operations)
        self.assertEqual(result['metrics']['blocked'], 1)
        self.assertEqual(result['events'][-1]['value'], 3815)

    def test_case_3816(self):
        operations = [
            dict(tx='a', action='begin'),
            dict(tx='a', action='write', key='k33', value=3816),
            dict(tx='b', action='begin'),
            dict(tx='b', action='read', key='k33'),
            dict(tx='a', action='rollback'),
            dict(tx='b', action='read', key='k33'),
        ]
        result = simulate(operations)
        self.assertEqual(result['metrics']['blocked'], 1)
        self.assertEqual(result['events'][-1]['value'], None)

    def test_case_3817(self):
        operations = [
            dict(tx='a', action='begin'),
            dict(tx='a', action='write', key='k34', value=3817),
            dict(tx='b', action='begin'),
            dict(tx='b', action='read', key='k34'),
            dict(tx='a', action='commit'),
            dict(tx='b', action='read', key='k34'),
        ]
        result = simulate(operations)
        self.assertEqual(result['metrics']['blocked'], 1)
        self.assertEqual(result['events'][-1]['value'], 3817)

    def test_case_3818(self):
        operations = [
            dict(tx='a', action='begin'),
            dict(tx='a', action='write', key='k35', value=3818),
            dict(tx='b', action='begin'),
            dict(tx='b', action='read', key='k35'),
            dict(tx='a', action='rollback'),
            dict(tx='b', action='read', key='k35'),
        ]
        result = simulate(operations)
        self.assertEqual(result['metrics']['blocked'], 1)
        self.assertEqual(result['events'][-1]['value'], None)

    def test_case_3819(self):
        operations = [
            dict(tx='a', action='begin'),
            dict(tx='a', action='write', key='k36', value=3819),
            dict(tx='b', action='begin'),
            dict(tx='b', action='read', key='k36'),
            dict(tx='a', action='commit'),
            dict(tx='b', action='read', key='k36'),
        ]
        result = simulate(operations)
        self.assertEqual(result['metrics']['blocked'], 1)
        self.assertEqual(result['events'][-1]['value'], 3819)

    def test_case_3820(self):
        operations = [
            dict(tx='a', action='begin'),
            dict(tx='a', action='write', key='k37', value=3820),
            dict(tx='b', action='begin'),
            dict(tx='b', action='read', key='k37'),
            dict(tx='a', action='rollback'),
            dict(tx='b', action='read', key='k37'),
        ]
        result = simulate(operations)
        self.assertEqual(result['metrics']['blocked'], 1)
        self.assertEqual(result['events'][-1]['value'], None)

    def test_case_3821(self):
        operations = [
            dict(tx='a', action='begin'),
            dict(tx='a', action='write', key='k38', value=3821),
            dict(tx='b', action='begin'),
            dict(tx='b', action='read', key='k38'),
            dict(tx='a', action='commit'),
            dict(tx='b', action='read', key='k38'),
        ]
        result = simulate(operations)
        self.assertEqual(result['metrics']['blocked'], 1)
        self.assertEqual(result['events'][-1]['value'], 3821)

    def test_case_3822(self):
        operations = [
            dict(tx='a', action='begin'),
            dict(tx='a', action='write', key='k39', value=3822),
            dict(tx='b', action='begin'),
            dict(tx='b', action='read', key='k39'),
            dict(tx='a', action='rollback'),
            dict(tx='b', action='read', key='k39'),
        ]
        result = simulate(operations)
        self.assertEqual(result['metrics']['blocked'], 1)
        self.assertEqual(result['events'][-1]['value'], None)

    def test_case_3823(self):
        operations = [
            dict(tx='a', action='begin'),
            dict(tx='a', action='write', key='k40', value=3823),
            dict(tx='b', action='begin'),
            dict(tx='b', action='read', key='k40'),
            dict(tx='a', action='commit'),
            dict(tx='b', action='read', key='k40'),
        ]
        result = simulate(operations)
        self.assertEqual(result['metrics']['blocked'], 1)
        self.assertEqual(result['events'][-1]['value'], 3823)

    def test_case_3824(self):
        operations = [
            dict(tx='a', action='begin'),
            dict(tx='a', action='write', key='k41', value=3824),
            dict(tx='b', action='begin'),
            dict(tx='b', action='read', key='k41'),
            dict(tx='a', action='rollback'),
            dict(tx='b', action='read', key='k41'),
        ]
        result = simulate(operations)
        self.assertEqual(result['metrics']['blocked'], 1)
        self.assertEqual(result['events'][-1]['value'], None)

    def test_case_3825(self):
        operations = [
            dict(tx='a', action='begin'),
            dict(tx='a', action='write', key='k42', value=3825),
            dict(tx='b', action='begin'),
            dict(tx='b', action='read', key='k42'),
            dict(tx='a', action='commit'),
            dict(tx='b', action='read', key='k42'),
        ]
        result = simulate(operations)
        self.assertEqual(result['metrics']['blocked'], 1)
        self.assertEqual(result['events'][-1]['value'], 3825)

    def test_case_3826(self):
        operations = [
            dict(tx='a', action='begin'),
            dict(tx='a', action='write', key='k43', value=3826),
            dict(tx='b', action='begin'),
            dict(tx='b', action='read', key='k43'),
            dict(tx='a', action='rollback'),
            dict(tx='b', action='read', key='k43'),
        ]
        result = simulate(operations)
        self.assertEqual(result['metrics']['blocked'], 1)
        self.assertEqual(result['events'][-1]['value'], None)

    def test_case_3827(self):
        operations = [
            dict(tx='a', action='begin'),
            dict(tx='a', action='write', key='k44', value=3827),
            dict(tx='b', action='begin'),
            dict(tx='b', action='read', key='k44'),
            dict(tx='a', action='commit'),
            dict(tx='b', action='read', key='k44'),
        ]
        result = simulate(operations)
        self.assertEqual(result['metrics']['blocked'], 1)
        self.assertEqual(result['events'][-1]['value'], 3827)

    def test_case_3828(self):
        operations = [
            dict(tx='a', action='begin'),
            dict(tx='a', action='write', key='k45', value=3828),
            dict(tx='b', action='begin'),
            dict(tx='b', action='read', key='k45'),
            dict(tx='a', action='rollback'),
            dict(tx='b', action='read', key='k45'),
        ]
        result = simulate(operations)
        self.assertEqual(result['metrics']['blocked'], 1)
        self.assertEqual(result['events'][-1]['value'], None)

    def test_case_3829(self):
        operations = [
            dict(tx='a', action='begin'),
            dict(tx='a', action='write', key='k46', value=3829),
            dict(tx='b', action='begin'),
            dict(tx='b', action='read', key='k46'),
            dict(tx='a', action='commit'),
            dict(tx='b', action='read', key='k46'),
        ]
        result = simulate(operations)
        self.assertEqual(result['metrics']['blocked'], 1)
        self.assertEqual(result['events'][-1]['value'], 3829)

    def test_case_3830(self):
        operations = [
            dict(tx='a', action='begin'),
            dict(tx='a', action='write', key='k47', value=3830),
            dict(tx='b', action='begin'),
            dict(tx='b', action='read', key='k47'),
            dict(tx='a', action='rollback'),
            dict(tx='b', action='read', key='k47'),
        ]
        result = simulate(operations)
        self.assertEqual(result['metrics']['blocked'], 1)
        self.assertEqual(result['events'][-1]['value'], None)

    def test_case_3831(self):
        operations = [
            dict(tx='a', action='begin'),
            dict(tx='a', action='write', key='k48', value=3831),
            dict(tx='b', action='begin'),
            dict(tx='b', action='read', key='k48'),
            dict(tx='a', action='commit'),
            dict(tx='b', action='read', key='k48'),
        ]
        result = simulate(operations)
        self.assertEqual(result['metrics']['blocked'], 1)
        self.assertEqual(result['events'][-1]['value'], 3831)

    def test_case_3832(self):
        operations = [
            dict(tx='a', action='begin'),
            dict(tx='a', action='write', key='k49', value=3832),
            dict(tx='b', action='begin'),
            dict(tx='b', action='read', key='k49'),
            dict(tx='a', action='rollback'),
            dict(tx='b', action='read', key='k49'),
        ]
        result = simulate(operations)
        self.assertEqual(result['metrics']['blocked'], 1)
        self.assertEqual(result['events'][-1]['value'], None)

    def test_case_3833(self):
        operations = [
            dict(tx='a', action='begin'),
            dict(tx='a', action='write', key='k50', value=3833),
            dict(tx='b', action='begin'),
            dict(tx='b', action='read', key='k50'),
            dict(tx='a', action='commit'),
            dict(tx='b', action='read', key='k50'),
        ]
        result = simulate(operations)
        self.assertEqual(result['metrics']['blocked'], 1)
        self.assertEqual(result['events'][-1]['value'], 3833)

    def test_case_3834(self):
        operations = [
            dict(tx='a', action='begin'),
            dict(tx='a', action='write', key='k51', value=3834),
            dict(tx='b', action='begin'),
            dict(tx='b', action='read', key='k51'),
            dict(tx='a', action='rollback'),
            dict(tx='b', action='read', key='k51'),
        ]
        result = simulate(operations)
        self.assertEqual(result['metrics']['blocked'], 1)
        self.assertEqual(result['events'][-1]['value'], None)

    def test_case_3835(self):
        operations = [
            dict(tx='a', action='begin'),
            dict(tx='a', action='write', key='k52', value=3835),
            dict(tx='b', action='begin'),
            dict(tx='b', action='read', key='k52'),
            dict(tx='a', action='commit'),
            dict(tx='b', action='read', key='k52'),
        ]
        result = simulate(operations)
        self.assertEqual(result['metrics']['blocked'], 1)
        self.assertEqual(result['events'][-1]['value'], 3835)

    def test_case_3836(self):
        operations = [
            dict(tx='a', action='begin'),
            dict(tx='a', action='write', key='k53', value=3836),
            dict(tx='b', action='begin'),
            dict(tx='b', action='read', key='k53'),
            dict(tx='a', action='rollback'),
            dict(tx='b', action='read', key='k53'),
        ]
        result = simulate(operations)
        self.assertEqual(result['metrics']['blocked'], 1)
        self.assertEqual(result['events'][-1]['value'], None)

    def test_case_3837(self):
        operations = [
            dict(tx='a', action='begin'),
            dict(tx='a', action='write', key='k54', value=3837),
            dict(tx='b', action='begin'),
            dict(tx='b', action='read', key='k54'),
            dict(tx='a', action='commit'),
            dict(tx='b', action='read', key='k54'),
        ]
        result = simulate(operations)
        self.assertEqual(result['metrics']['blocked'], 1)
        self.assertEqual(result['events'][-1]['value'], 3837)

    def test_case_3838(self):
        operations = [
            dict(tx='a', action='begin'),
            dict(tx='a', action='write', key='k55', value=3838),
            dict(tx='b', action='begin'),
            dict(tx='b', action='read', key='k55'),
            dict(tx='a', action='rollback'),
            dict(tx='b', action='read', key='k55'),
        ]
        result = simulate(operations)
        self.assertEqual(result['metrics']['blocked'], 1)
        self.assertEqual(result['events'][-1]['value'], None)

    def test_case_3839(self):
        operations = [
            dict(tx='a', action='begin'),
            dict(tx='a', action='write', key='k56', value=3839),
            dict(tx='b', action='begin'),
            dict(tx='b', action='read', key='k56'),
            dict(tx='a', action='commit'),
            dict(tx='b', action='read', key='k56'),
        ]
        result = simulate(operations)
        self.assertEqual(result['metrics']['blocked'], 1)
        self.assertEqual(result['events'][-1]['value'], 3839)

    def test_case_3840(self):
        operations = [
            dict(tx='a', action='begin'),
            dict(tx='a', action='write', key='k57', value=3840),
            dict(tx='b', action='begin'),
            dict(tx='b', action='read', key='k57'),
            dict(tx='a', action='rollback'),
            dict(tx='b', action='read', key='k57'),
        ]
        result = simulate(operations)
        self.assertEqual(result['metrics']['blocked'], 1)
        self.assertEqual(result['events'][-1]['value'], None)

    def test_case_3841(self):
        operations = [
            dict(tx='a', action='begin'),
            dict(tx='a', action='write', key='k58', value=3841),
            dict(tx='b', action='begin'),
            dict(tx='b', action='read', key='k58'),
            dict(tx='a', action='commit'),
            dict(tx='b', action='read', key='k58'),
        ]
        result = simulate(operations)
        self.assertEqual(result['metrics']['blocked'], 1)
        self.assertEqual(result['events'][-1]['value'], 3841)

    def test_case_3842(self):
        operations = [
            dict(tx='a', action='begin'),
            dict(tx='a', action='write', key='k59', value=3842),
            dict(tx='b', action='begin'),
            dict(tx='b', action='read', key='k59'),
            dict(tx='a', action='rollback'),
            dict(tx='b', action='read', key='k59'),
        ]
        result = simulate(operations)
        self.assertEqual(result['metrics']['blocked'], 1)
        self.assertEqual(result['events'][-1]['value'], None)

    def test_case_3843(self):
        operations = [
            dict(tx='a', action='begin'),
            dict(tx='a', action='write', key='k60', value=3843),
            dict(tx='b', action='begin'),
            dict(tx='b', action='read', key='k60'),
            dict(tx='a', action='commit'),
            dict(tx='b', action='read', key='k60'),
        ]
        result = simulate(operations)
        self.assertEqual(result['metrics']['blocked'], 1)
        self.assertEqual(result['events'][-1]['value'], 3843)

    def test_case_3844(self):
        operations = [
            dict(tx='a', action='begin'),
            dict(tx='a', action='write', key='k61', value=3844),
            dict(tx='b', action='begin'),
            dict(tx='b', action='read', key='k61'),
            dict(tx='a', action='rollback'),
            dict(tx='b', action='read', key='k61'),
        ]
        result = simulate(operations)
        self.assertEqual(result['metrics']['blocked'], 1)
        self.assertEqual(result['events'][-1]['value'], None)

    def test_case_3845(self):
        operations = [
            dict(tx='a', action='begin'),
            dict(tx='a', action='write', key='k62', value=3845),
            dict(tx='b', action='begin'),
            dict(tx='b', action='read', key='k62'),
            dict(tx='a', action='commit'),
            dict(tx='b', action='read', key='k62'),
        ]
        result = simulate(operations)
        self.assertEqual(result['metrics']['blocked'], 1)
        self.assertEqual(result['events'][-1]['value'], 3845)

    def test_case_3846(self):
        operations = [
            dict(tx='a', action='begin'),
            dict(tx='a', action='write', key='k63', value=3846),
            dict(tx='b', action='begin'),
            dict(tx='b', action='read', key='k63'),
            dict(tx='a', action='rollback'),
            dict(tx='b', action='read', key='k63'),
        ]
        result = simulate(operations)
        self.assertEqual(result['metrics']['blocked'], 1)
        self.assertEqual(result['events'][-1]['value'], None)

    def test_case_3847(self):
        operations = [
            dict(tx='a', action='begin'),
            dict(tx='a', action='write', key='k64', value=3847),
            dict(tx='b', action='begin'),
            dict(tx='b', action='read', key='k64'),
            dict(tx='a', action='commit'),
            dict(tx='b', action='read', key='k64'),
        ]
        result = simulate(operations)
        self.assertEqual(result['metrics']['blocked'], 1)
        self.assertEqual(result['events'][-1]['value'], 3847)

    def test_case_3848(self):
        operations = [
            dict(tx='a', action='begin'),
            dict(tx='a', action='write', key='k65', value=3848),
            dict(tx='b', action='begin'),
            dict(tx='b', action='read', key='k65'),
            dict(tx='a', action='rollback'),
            dict(tx='b', action='read', key='k65'),
        ]
        result = simulate(operations)
        self.assertEqual(result['metrics']['blocked'], 1)
        self.assertEqual(result['events'][-1]['value'], None)

    def test_case_3849(self):
        operations = [
            dict(tx='a', action='begin'),
            dict(tx='a', action='write', key='k66', value=3849),
            dict(tx='b', action='begin'),
            dict(tx='b', action='read', key='k66'),
            dict(tx='a', action='commit'),
            dict(tx='b', action='read', key='k66'),
        ]
        result = simulate(operations)
        self.assertEqual(result['metrics']['blocked'], 1)
        self.assertEqual(result['events'][-1]['value'], 3849)

    def test_case_3850(self):
        operations = [
            dict(tx='a', action='begin'),
            dict(tx='a', action='write', key='k67', value=3850),
            dict(tx='b', action='begin'),
            dict(tx='b', action='read', key='k67'),
            dict(tx='a', action='rollback'),
            dict(tx='b', action='read', key='k67'),
        ]
        result = simulate(operations)
        self.assertEqual(result['metrics']['blocked'], 1)
        self.assertEqual(result['events'][-1]['value'], None)

    def test_case_3851(self):
        operations = [
            dict(tx='a', action='begin'),
            dict(tx='a', action='write', key='k68', value=3851),
            dict(tx='b', action='begin'),
            dict(tx='b', action='read', key='k68'),
            dict(tx='a', action='commit'),
            dict(tx='b', action='read', key='k68'),
        ]
        result = simulate(operations)
        self.assertEqual(result['metrics']['blocked'], 1)
        self.assertEqual(result['events'][-1]['value'], 3851)

    def test_case_3852(self):
        operations = [
            dict(tx='a', action='begin'),
            dict(tx='a', action='write', key='k69', value=3852),
            dict(tx='b', action='begin'),
            dict(tx='b', action='read', key='k69'),
            dict(tx='a', action='rollback'),
            dict(tx='b', action='read', key='k69'),
        ]
        result = simulate(operations)
        self.assertEqual(result['metrics']['blocked'], 1)
        self.assertEqual(result['events'][-1]['value'], None)

    def test_case_3853(self):
        operations = [
            dict(tx='a', action='begin'),
            dict(tx='a', action='write', key='k70', value=3853),
            dict(tx='b', action='begin'),
            dict(tx='b', action='read', key='k70'),
            dict(tx='a', action='commit'),
            dict(tx='b', action='read', key='k70'),
        ]
        result = simulate(operations)
        self.assertEqual(result['metrics']['blocked'], 1)
        self.assertEqual(result['events'][-1]['value'], 3853)

    def test_case_3854(self):
        operations = [
            dict(tx='a', action='begin'),
            dict(tx='a', action='write', key='k71', value=3854),
            dict(tx='b', action='begin'),
            dict(tx='b', action='read', key='k71'),
            dict(tx='a', action='rollback'),
            dict(tx='b', action='read', key='k71'),
        ]
        result = simulate(operations)
        self.assertEqual(result['metrics']['blocked'], 1)
        self.assertEqual(result['events'][-1]['value'], None)

    def test_case_3855(self):
        operations = [
            dict(tx='a', action='begin'),
            dict(tx='a', action='write', key='k72', value=3855),
            dict(tx='b', action='begin'),
            dict(tx='b', action='read', key='k72'),
            dict(tx='a', action='commit'),
            dict(tx='b', action='read', key='k72'),
        ]
        result = simulate(operations)
        self.assertEqual(result['metrics']['blocked'], 1)
        self.assertEqual(result['events'][-1]['value'], 3855)

    def test_case_3856(self):
        operations = [
            dict(tx='a', action='begin'),
            dict(tx='a', action='write', key='k73', value=3856),
            dict(tx='b', action='begin'),
            dict(tx='b', action='read', key='k73'),
            dict(tx='a', action='rollback'),
            dict(tx='b', action='read', key='k73'),
        ]
        result = simulate(operations)
        self.assertEqual(result['metrics']['blocked'], 1)
        self.assertEqual(result['events'][-1]['value'], None)

    def test_case_3857(self):
        operations = [
            dict(tx='a', action='begin'),
            dict(tx='a', action='write', key='k74', value=3857),
            dict(tx='b', action='begin'),
            dict(tx='b', action='read', key='k74'),
            dict(tx='a', action='commit'),
            dict(tx='b', action='read', key='k74'),
        ]
        result = simulate(operations)
        self.assertEqual(result['metrics']['blocked'], 1)
        self.assertEqual(result['events'][-1]['value'], 3857)

    def test_case_3858(self):
        operations = [
            dict(tx='a', action='begin'),
            dict(tx='a', action='write', key='k75', value=3858),
            dict(tx='b', action='begin'),
            dict(tx='b', action='read', key='k75'),
            dict(tx='a', action='rollback'),
            dict(tx='b', action='read', key='k75'),
        ]
        result = simulate(operations)
        self.assertEqual(result['metrics']['blocked'], 1)
        self.assertEqual(result['events'][-1]['value'], None)

    def test_case_3859(self):
        operations = [
            dict(tx='a', action='begin'),
            dict(tx='a', action='write', key='k76', value=3859),
            dict(tx='b', action='begin'),
            dict(tx='b', action='read', key='k76'),
            dict(tx='a', action='commit'),
            dict(tx='b', action='read', key='k76'),
        ]
        result = simulate(operations)
        self.assertEqual(result['metrics']['blocked'], 1)
        self.assertEqual(result['events'][-1]['value'], 3859)

    def test_case_3860(self):
        operations = [
            dict(tx='a', action='begin'),
            dict(tx='a', action='write', key='k77', value=3860),
            dict(tx='b', action='begin'),
            dict(tx='b', action='read', key='k77'),
            dict(tx='a', action='rollback'),
            dict(tx='b', action='read', key='k77'),
        ]
        result = simulate(operations)
        self.assertEqual(result['metrics']['blocked'], 1)
        self.assertEqual(result['events'][-1]['value'], None)

    def test_case_3861(self):
        operations = [
            dict(tx='a', action='begin'),
            dict(tx='a', action='write', key='k78', value=3861),
            dict(tx='b', action='begin'),
            dict(tx='b', action='read', key='k78'),
            dict(tx='a', action='commit'),
            dict(tx='b', action='read', key='k78'),
        ]
        result = simulate(operations)
        self.assertEqual(result['metrics']['blocked'], 1)
        self.assertEqual(result['events'][-1]['value'], 3861)

    def test_case_3862(self):
        operations = [
            dict(tx='a', action='begin'),
            dict(tx='a', action='write', key='k79', value=3862),
            dict(tx='b', action='begin'),
            dict(tx='b', action='read', key='k79'),
            dict(tx='a', action='rollback'),
            dict(tx='b', action='read', key='k79'),
        ]
        result = simulate(operations)
        self.assertEqual(result['metrics']['blocked'], 1)
        self.assertEqual(result['events'][-1]['value'], None)

    def test_case_3863(self):
        operations = [
            dict(tx='a', action='begin'),
            dict(tx='a', action='write', key='k80', value=3863),
            dict(tx='b', action='begin'),
            dict(tx='b', action='read', key='k80'),
            dict(tx='a', action='commit'),
            dict(tx='b', action='read', key='k80'),
        ]
        result = simulate(operations)
        self.assertEqual(result['metrics']['blocked'], 1)
        self.assertEqual(result['events'][-1]['value'], 3863)

    def test_case_3864(self):
        operations = [
            dict(tx='a', action='begin'),
            dict(tx='a', action='write', key='k81', value=3864),
            dict(tx='b', action='begin'),
            dict(tx='b', action='read', key='k81'),
            dict(tx='a', action='rollback'),
            dict(tx='b', action='read', key='k81'),
        ]
        result = simulate(operations)
        self.assertEqual(result['metrics']['blocked'], 1)
        self.assertEqual(result['events'][-1]['value'], None)

    def test_case_3865(self):
        operations = [
            dict(tx='a', action='begin'),
            dict(tx='a', action='write', key='k82', value=3865),
            dict(tx='b', action='begin'),
            dict(tx='b', action='read', key='k82'),
            dict(tx='a', action='commit'),
            dict(tx='b', action='read', key='k82'),
        ]
        result = simulate(operations)
        self.assertEqual(result['metrics']['blocked'], 1)
        self.assertEqual(result['events'][-1]['value'], 3865)

    def test_case_3866(self):
        operations = [
            dict(tx='a', action='begin'),
            dict(tx='a', action='write', key='k83', value=3866),
            dict(tx='b', action='begin'),
            dict(tx='b', action='read', key='k83'),
            dict(tx='a', action='rollback'),
            dict(tx='b', action='read', key='k83'),
        ]
        result = simulate(operations)
        self.assertEqual(result['metrics']['blocked'], 1)
        self.assertEqual(result['events'][-1]['value'], None)

    def test_case_3867(self):
        operations = [
            dict(tx='a', action='begin'),
            dict(tx='a', action='write', key='k84', value=3867),
            dict(tx='b', action='begin'),
            dict(tx='b', action='read', key='k84'),
            dict(tx='a', action='commit'),
            dict(tx='b', action='read', key='k84'),
        ]
        result = simulate(operations)
        self.assertEqual(result['metrics']['blocked'], 1)
        self.assertEqual(result['events'][-1]['value'], 3867)

    def test_case_3868(self):
        operations = [
            dict(tx='a', action='begin'),
            dict(tx='a', action='write', key='k85', value=3868),
            dict(tx='b', action='begin'),
            dict(tx='b', action='read', key='k85'),
            dict(tx='a', action='rollback'),
            dict(tx='b', action='read', key='k85'),
        ]
        result = simulate(operations)
        self.assertEqual(result['metrics']['blocked'], 1)
        self.assertEqual(result['events'][-1]['value'], None)

    def test_case_3869(self):
        operations = [
            dict(tx='a', action='begin'),
            dict(tx='a', action='write', key='k86', value=3869),
            dict(tx='b', action='begin'),
            dict(tx='b', action='read', key='k86'),
            dict(tx='a', action='commit'),
            dict(tx='b', action='read', key='k86'),
        ]
        result = simulate(operations)
        self.assertEqual(result['metrics']['blocked'], 1)
        self.assertEqual(result['events'][-1]['value'], 3869)

    def test_case_3870(self):
        operations = [
            dict(tx='a', action='begin'),
            dict(tx='a', action='write', key='k87', value=3870),
            dict(tx='b', action='begin'),
            dict(tx='b', action='read', key='k87'),
            dict(tx='a', action='rollback'),
            dict(tx='b', action='read', key='k87'),
        ]
        result = simulate(operations)
        self.assertEqual(result['metrics']['blocked'], 1)
        self.assertEqual(result['events'][-1]['value'], None)

    def test_case_3871(self):
        operations = [
            dict(tx='a', action='begin'),
            dict(tx='a', action='write', key='k88', value=3871),
            dict(tx='b', action='begin'),
            dict(tx='b', action='read', key='k88'),
            dict(tx='a', action='commit'),
            dict(tx='b', action='read', key='k88'),
        ]
        result = simulate(operations)
        self.assertEqual(result['metrics']['blocked'], 1)
        self.assertEqual(result['events'][-1]['value'], 3871)

    def test_case_3872(self):
        operations = [
            dict(tx='a', action='begin'),
            dict(tx='a', action='write', key='k89', value=3872),
            dict(tx='b', action='begin'),
            dict(tx='b', action='read', key='k89'),
            dict(tx='a', action='rollback'),
            dict(tx='b', action='read', key='k89'),
        ]
        result = simulate(operations)
        self.assertEqual(result['metrics']['blocked'], 1)
        self.assertEqual(result['events'][-1]['value'], None)

    def test_case_3873(self):
        operations = [
            dict(tx='a', action='begin'),
            dict(tx='a', action='write', key='k90', value=3873),
            dict(tx='b', action='begin'),
            dict(tx='b', action='read', key='k90'),
            dict(tx='a', action='commit'),
            dict(tx='b', action='read', key='k90'),
        ]
        result = simulate(operations)
        self.assertEqual(result['metrics']['blocked'], 1)
        self.assertEqual(result['events'][-1]['value'], 3873)

    def test_case_3874(self):
        operations = [
            dict(tx='a', action='begin'),
            dict(tx='a', action='write', key='k91', value=3874),
            dict(tx='b', action='begin'),
            dict(tx='b', action='read', key='k91'),
            dict(tx='a', action='rollback'),
            dict(tx='b', action='read', key='k91'),
        ]
        result = simulate(operations)
        self.assertEqual(result['metrics']['blocked'], 1)
        self.assertEqual(result['events'][-1]['value'], None)

    def test_case_3875(self):
        operations = [
            dict(tx='a', action='begin'),
            dict(tx='a', action='write', key='k92', value=3875),
            dict(tx='b', action='begin'),
            dict(tx='b', action='read', key='k92'),
            dict(tx='a', action='commit'),
            dict(tx='b', action='read', key='k92'),
        ]
        result = simulate(operations)
        self.assertEqual(result['metrics']['blocked'], 1)
        self.assertEqual(result['events'][-1]['value'], 3875)

    def test_case_3876(self):
        operations = [
            dict(tx='a', action='begin'),
            dict(tx='a', action='write', key='k93', value=3876),
            dict(tx='b', action='begin'),
            dict(tx='b', action='read', key='k93'),
            dict(tx='a', action='rollback'),
            dict(tx='b', action='read', key='k93'),
        ]
        result = simulate(operations)
        self.assertEqual(result['metrics']['blocked'], 1)
        self.assertEqual(result['events'][-1]['value'], None)

    def test_case_3877(self):
        operations = [
            dict(tx='a', action='begin'),
            dict(tx='a', action='write', key='k94', value=3877),
            dict(tx='b', action='begin'),
            dict(tx='b', action='read', key='k94'),
            dict(tx='a', action='commit'),
            dict(tx='b', action='read', key='k94'),
        ]
        result = simulate(operations)
        self.assertEqual(result['metrics']['blocked'], 1)
        self.assertEqual(result['events'][-1]['value'], 3877)

    def test_case_3878(self):
        operations = [
            dict(tx='a', action='begin'),
            dict(tx='a', action='write', key='k95', value=3878),
            dict(tx='b', action='begin'),
            dict(tx='b', action='read', key='k95'),
            dict(tx='a', action='rollback'),
            dict(tx='b', action='read', key='k95'),
        ]
        result = simulate(operations)
        self.assertEqual(result['metrics']['blocked'], 1)
        self.assertEqual(result['events'][-1]['value'], None)

    def test_case_3879(self):
        operations = [
            dict(tx='a', action='begin'),
            dict(tx='a', action='write', key='k96', value=3879),
            dict(tx='b', action='begin'),
            dict(tx='b', action='read', key='k96'),
            dict(tx='a', action='commit'),
            dict(tx='b', action='read', key='k96'),
        ]
        result = simulate(operations)
        self.assertEqual(result['metrics']['blocked'], 1)
        self.assertEqual(result['events'][-1]['value'], 3879)

    def test_case_3880(self):
        operations = [
            dict(tx='a', action='begin'),
            dict(tx='a', action='write', key='k0', value=3880),
            dict(tx='b', action='begin'),
            dict(tx='b', action='read', key='k0'),
            dict(tx='a', action='rollback'),
            dict(tx='b', action='read', key='k0'),
        ]
        result = simulate(operations)
        self.assertEqual(result['metrics']['blocked'], 1)
        self.assertEqual(result['events'][-1]['value'], None)

    def test_case_3881(self):
        operations = [
            dict(tx='a', action='begin'),
            dict(tx='a', action='write', key='k1', value=3881),
            dict(tx='b', action='begin'),
            dict(tx='b', action='read', key='k1'),
            dict(tx='a', action='commit'),
            dict(tx='b', action='read', key='k1'),
        ]
        result = simulate(operations)
        self.assertEqual(result['metrics']['blocked'], 1)
        self.assertEqual(result['events'][-1]['value'], 3881)

    def test_case_3882(self):
        operations = [
            dict(tx='a', action='begin'),
            dict(tx='a', action='write', key='k2', value=3882),
            dict(tx='b', action='begin'),
            dict(tx='b', action='read', key='k2'),
            dict(tx='a', action='rollback'),
            dict(tx='b', action='read', key='k2'),
        ]
        result = simulate(operations)
        self.assertEqual(result['metrics']['blocked'], 1)
        self.assertEqual(result['events'][-1]['value'], None)

    def test_case_3883(self):
        operations = [
            dict(tx='a', action='begin'),
            dict(tx='a', action='write', key='k3', value=3883),
            dict(tx='b', action='begin'),
            dict(tx='b', action='read', key='k3'),
            dict(tx='a', action='commit'),
            dict(tx='b', action='read', key='k3'),
        ]
        result = simulate(operations)
        self.assertEqual(result['metrics']['blocked'], 1)
        self.assertEqual(result['events'][-1]['value'], 3883)

    def test_case_3884(self):
        operations = [
            dict(tx='a', action='begin'),
            dict(tx='a', action='write', key='k4', value=3884),
            dict(tx='b', action='begin'),
            dict(tx='b', action='read', key='k4'),
            dict(tx='a', action='rollback'),
            dict(tx='b', action='read', key='k4'),
        ]
        result = simulate(operations)
        self.assertEqual(result['metrics']['blocked'], 1)
        self.assertEqual(result['events'][-1]['value'], None)

    def test_case_3885(self):
        operations = [
            dict(tx='a', action='begin'),
            dict(tx='a', action='write', key='k5', value=3885),
            dict(tx='b', action='begin'),
            dict(tx='b', action='read', key='k5'),
            dict(tx='a', action='commit'),
            dict(tx='b', action='read', key='k5'),
        ]
        result = simulate(operations)
        self.assertEqual(result['metrics']['blocked'], 1)
        self.assertEqual(result['events'][-1]['value'], 3885)

    def test_case_3886(self):
        operations = [
            dict(tx='a', action='begin'),
            dict(tx='a', action='write', key='k6', value=3886),
            dict(tx='b', action='begin'),
            dict(tx='b', action='read', key='k6'),
            dict(tx='a', action='rollback'),
            dict(tx='b', action='read', key='k6'),
        ]
        result = simulate(operations)
        self.assertEqual(result['metrics']['blocked'], 1)
        self.assertEqual(result['events'][-1]['value'], None)

    def test_case_3887(self):
        operations = [
            dict(tx='a', action='begin'),
            dict(tx='a', action='write', key='k7', value=3887),
            dict(tx='b', action='begin'),
            dict(tx='b', action='read', key='k7'),
            dict(tx='a', action='commit'),
            dict(tx='b', action='read', key='k7'),
        ]
        result = simulate(operations)
        self.assertEqual(result['metrics']['blocked'], 1)
        self.assertEqual(result['events'][-1]['value'], 3887)

    def test_case_3888(self):
        operations = [
            dict(tx='a', action='begin'),
            dict(tx='a', action='write', key='k8', value=3888),
            dict(tx='b', action='begin'),
            dict(tx='b', action='read', key='k8'),
            dict(tx='a', action='rollback'),
            dict(tx='b', action='read', key='k8'),
        ]
        result = simulate(operations)
        self.assertEqual(result['metrics']['blocked'], 1)
        self.assertEqual(result['events'][-1]['value'], None)

    def test_case_3889(self):
        operations = [
            dict(tx='a', action='begin'),
            dict(tx='a', action='write', key='k9', value=3889),
            dict(tx='b', action='begin'),
            dict(tx='b', action='read', key='k9'),
            dict(tx='a', action='commit'),
            dict(tx='b', action='read', key='k9'),
        ]
        result = simulate(operations)
        self.assertEqual(result['metrics']['blocked'], 1)
        self.assertEqual(result['events'][-1]['value'], 3889)

    def test_case_3890(self):
        operations = [
            dict(tx='a', action='begin'),
            dict(tx='a', action='write', key='k10', value=3890),
            dict(tx='b', action='begin'),
            dict(tx='b', action='read', key='k10'),
            dict(tx='a', action='rollback'),
            dict(tx='b', action='read', key='k10'),
        ]
        result = simulate(operations)
        self.assertEqual(result['metrics']['blocked'], 1)
        self.assertEqual(result['events'][-1]['value'], None)

    def test_case_3891(self):
        operations = [
            dict(tx='a', action='begin'),
            dict(tx='a', action='write', key='k11', value=3891),
            dict(tx='b', action='begin'),
            dict(tx='b', action='read', key='k11'),
            dict(tx='a', action='commit'),
            dict(tx='b', action='read', key='k11'),
        ]
        result = simulate(operations)
        self.assertEqual(result['metrics']['blocked'], 1)
        self.assertEqual(result['events'][-1]['value'], 3891)

    def test_case_3892(self):
        operations = [
            dict(tx='a', action='begin'),
            dict(tx='a', action='write', key='k12', value=3892),
            dict(tx='b', action='begin'),
            dict(tx='b', action='read', key='k12'),
            dict(tx='a', action='rollback'),
            dict(tx='b', action='read', key='k12'),
        ]
        result = simulate(operations)
        self.assertEqual(result['metrics']['blocked'], 1)
        self.assertEqual(result['events'][-1]['value'], None)

    def test_case_3893(self):
        operations = [
            dict(tx='a', action='begin'),
            dict(tx='a', action='write', key='k13', value=3893),
            dict(tx='b', action='begin'),
            dict(tx='b', action='read', key='k13'),
            dict(tx='a', action='commit'),
            dict(tx='b', action='read', key='k13'),
        ]
        result = simulate(operations)
        self.assertEqual(result['metrics']['blocked'], 1)
        self.assertEqual(result['events'][-1]['value'], 3893)

    def test_case_3894(self):
        operations = [
            dict(tx='a', action='begin'),
            dict(tx='a', action='write', key='k14', value=3894),
            dict(tx='b', action='begin'),
            dict(tx='b', action='read', key='k14'),
            dict(tx='a', action='rollback'),
            dict(tx='b', action='read', key='k14'),
        ]
        result = simulate(operations)
        self.assertEqual(result['metrics']['blocked'], 1)
        self.assertEqual(result['events'][-1]['value'], None)

    def test_case_3895(self):
        operations = [
            dict(tx='a', action='begin'),
            dict(tx='a', action='write', key='k15', value=3895),
            dict(tx='b', action='begin'),
            dict(tx='b', action='read', key='k15'),
            dict(tx='a', action='commit'),
            dict(tx='b', action='read', key='k15'),
        ]
        result = simulate(operations)
        self.assertEqual(result['metrics']['blocked'], 1)
        self.assertEqual(result['events'][-1]['value'], 3895)

    def test_case_3896(self):
        operations = [
            dict(tx='a', action='begin'),
            dict(tx='a', action='write', key='k16', value=3896),
            dict(tx='b', action='begin'),
            dict(tx='b', action='read', key='k16'),
            dict(tx='a', action='rollback'),
            dict(tx='b', action='read', key='k16'),
        ]
        result = simulate(operations)
        self.assertEqual(result['metrics']['blocked'], 1)
        self.assertEqual(result['events'][-1]['value'], None)

    def test_case_3897(self):
        operations = [
            dict(tx='a', action='begin'),
            dict(tx='a', action='write', key='k17', value=3897),
            dict(tx='b', action='begin'),
            dict(tx='b', action='read', key='k17'),
            dict(tx='a', action='commit'),
            dict(tx='b', action='read', key='k17'),
        ]
        result = simulate(operations)
        self.assertEqual(result['metrics']['blocked'], 1)
        self.assertEqual(result['events'][-1]['value'], 3897)

    def test_case_3898(self):
        operations = [
            dict(tx='a', action='begin'),
            dict(tx='a', action='write', key='k18', value=3898),
            dict(tx='b', action='begin'),
            dict(tx='b', action='read', key='k18'),
            dict(tx='a', action='rollback'),
            dict(tx='b', action='read', key='k18'),
        ]
        result = simulate(operations)
        self.assertEqual(result['metrics']['blocked'], 1)
        self.assertEqual(result['events'][-1]['value'], None)

    def test_case_3899(self):
        operations = [
            dict(tx='a', action='begin'),
            dict(tx='a', action='write', key='k19', value=3899),
            dict(tx='b', action='begin'),
            dict(tx='b', action='read', key='k19'),
            dict(tx='a', action='commit'),
            dict(tx='b', action='read', key='k19'),
        ]
        result = simulate(operations)
        self.assertEqual(result['metrics']['blocked'], 1)
        self.assertEqual(result['events'][-1]['value'], 3899)

    def test_case_3900(self):
        operations = [
            dict(tx='a', action='begin'),
            dict(tx='a', action='write', key='k20', value=3900),
            dict(tx='b', action='begin'),
            dict(tx='b', action='read', key='k20'),
            dict(tx='a', action='rollback'),
            dict(tx='b', action='read', key='k20'),
        ]
        result = simulate(operations)
        self.assertEqual(result['metrics']['blocked'], 1)
        self.assertEqual(result['events'][-1]['value'], None)

    def test_case_3901(self):
        operations = [
            dict(tx='a', action='begin'),
            dict(tx='a', action='write', key='k21', value=3901),
            dict(tx='b', action='begin'),
            dict(tx='b', action='read', key='k21'),
            dict(tx='a', action='commit'),
            dict(tx='b', action='read', key='k21'),
        ]
        result = simulate(operations)
        self.assertEqual(result['metrics']['blocked'], 1)
        self.assertEqual(result['events'][-1]['value'], 3901)

    def test_case_3902(self):
        operations = [
            dict(tx='a', action='begin'),
            dict(tx='a', action='write', key='k22', value=3902),
            dict(tx='b', action='begin'),
            dict(tx='b', action='read', key='k22'),
            dict(tx='a', action='rollback'),
            dict(tx='b', action='read', key='k22'),
        ]
        result = simulate(operations)
        self.assertEqual(result['metrics']['blocked'], 1)
        self.assertEqual(result['events'][-1]['value'], None)

    def test_case_3903(self):
        operations = [
            dict(tx='a', action='begin'),
            dict(tx='a', action='write', key='k23', value=3903),
            dict(tx='b', action='begin'),
            dict(tx='b', action='read', key='k23'),
            dict(tx='a', action='commit'),
            dict(tx='b', action='read', key='k23'),
        ]
        result = simulate(operations)
        self.assertEqual(result['metrics']['blocked'], 1)
        self.assertEqual(result['events'][-1]['value'], 3903)

    def test_case_3904(self):
        operations = [
            dict(tx='a', action='begin'),
            dict(tx='a', action='write', key='k24', value=3904),
            dict(tx='b', action='begin'),
            dict(tx='b', action='read', key='k24'),
            dict(tx='a', action='rollback'),
            dict(tx='b', action='read', key='k24'),
        ]
        result = simulate(operations)
        self.assertEqual(result['metrics']['blocked'], 1)
        self.assertEqual(result['events'][-1]['value'], None)

    def test_case_3905(self):
        operations = [
            dict(tx='a', action='begin'),
            dict(tx='a', action='write', key='k25', value=3905),
            dict(tx='b', action='begin'),
            dict(tx='b', action='read', key='k25'),
            dict(tx='a', action='commit'),
            dict(tx='b', action='read', key='k25'),
        ]
        result = simulate(operations)
        self.assertEqual(result['metrics']['blocked'], 1)
        self.assertEqual(result['events'][-1]['value'], 3905)

    def test_case_3906(self):
        operations = [
            dict(tx='a', action='begin'),
            dict(tx='a', action='write', key='k26', value=3906),
            dict(tx='b', action='begin'),
            dict(tx='b', action='read', key='k26'),
            dict(tx='a', action='rollback'),
            dict(tx='b', action='read', key='k26'),
        ]
        result = simulate(operations)
        self.assertEqual(result['metrics']['blocked'], 1)
        self.assertEqual(result['events'][-1]['value'], None)

    def test_case_3907(self):
        operations = [
            dict(tx='a', action='begin'),
            dict(tx='a', action='write', key='k27', value=3907),
            dict(tx='b', action='begin'),
            dict(tx='b', action='read', key='k27'),
            dict(tx='a', action='commit'),
            dict(tx='b', action='read', key='k27'),
        ]
        result = simulate(operations)
        self.assertEqual(result['metrics']['blocked'], 1)
        self.assertEqual(result['events'][-1]['value'], 3907)

    def test_case_3908(self):
        operations = [
            dict(tx='a', action='begin'),
            dict(tx='a', action='write', key='k28', value=3908),
            dict(tx='b', action='begin'),
            dict(tx='b', action='read', key='k28'),
            dict(tx='a', action='rollback'),
            dict(tx='b', action='read', key='k28'),
        ]
        result = simulate(operations)
        self.assertEqual(result['metrics']['blocked'], 1)
        self.assertEqual(result['events'][-1]['value'], None)

    def test_case_3909(self):
        operations = [
            dict(tx='a', action='begin'),
            dict(tx='a', action='write', key='k29', value=3909),
            dict(tx='b', action='begin'),
            dict(tx='b', action='read', key='k29'),
            dict(tx='a', action='commit'),
            dict(tx='b', action='read', key='k29'),
        ]
        result = simulate(operations)
        self.assertEqual(result['metrics']['blocked'], 1)
        self.assertEqual(result['events'][-1]['value'], 3909)

    def test_case_3910(self):
        operations = [
            dict(tx='a', action='begin'),
            dict(tx='a', action='write', key='k30', value=3910),
            dict(tx='b', action='begin'),
            dict(tx='b', action='read', key='k30'),
            dict(tx='a', action='rollback'),
            dict(tx='b', action='read', key='k30'),
        ]
        result = simulate(operations)
        self.assertEqual(result['metrics']['blocked'], 1)
        self.assertEqual(result['events'][-1]['value'], None)

    def test_case_3911(self):
        operations = [
            dict(tx='a', action='begin'),
            dict(tx='a', action='write', key='k31', value=3911),
            dict(tx='b', action='begin'),
            dict(tx='b', action='read', key='k31'),
            dict(tx='a', action='commit'),
            dict(tx='b', action='read', key='k31'),
        ]
        result = simulate(operations)
        self.assertEqual(result['metrics']['blocked'], 1)
        self.assertEqual(result['events'][-1]['value'], 3911)

    def test_case_3912(self):
        operations = [
            dict(tx='a', action='begin'),
            dict(tx='a', action='write', key='k32', value=3912),
            dict(tx='b', action='begin'),
            dict(tx='b', action='read', key='k32'),
            dict(tx='a', action='rollback'),
            dict(tx='b', action='read', key='k32'),
        ]
        result = simulate(operations)
        self.assertEqual(result['metrics']['blocked'], 1)
        self.assertEqual(result['events'][-1]['value'], None)

    def test_case_3913(self):
        operations = [
            dict(tx='a', action='begin'),
            dict(tx='a', action='write', key='k33', value=3913),
            dict(tx='b', action='begin'),
            dict(tx='b', action='read', key='k33'),
            dict(tx='a', action='commit'),
            dict(tx='b', action='read', key='k33'),
        ]
        result = simulate(operations)
        self.assertEqual(result['metrics']['blocked'], 1)
        self.assertEqual(result['events'][-1]['value'], 3913)

    def test_case_3914(self):
        operations = [
            dict(tx='a', action='begin'),
            dict(tx='a', action='write', key='k34', value=3914),
            dict(tx='b', action='begin'),
            dict(tx='b', action='read', key='k34'),
            dict(tx='a', action='rollback'),
            dict(tx='b', action='read', key='k34'),
        ]
        result = simulate(operations)
        self.assertEqual(result['metrics']['blocked'], 1)
        self.assertEqual(result['events'][-1]['value'], None)

    def test_case_3915(self):
        operations = [
            dict(tx='a', action='begin'),
            dict(tx='a', action='write', key='k35', value=3915),
            dict(tx='b', action='begin'),
            dict(tx='b', action='read', key='k35'),
            dict(tx='a', action='commit'),
            dict(tx='b', action='read', key='k35'),
        ]
        result = simulate(operations)
        self.assertEqual(result['metrics']['blocked'], 1)
        self.assertEqual(result['events'][-1]['value'], 3915)

    def test_case_3916(self):
        operations = [
            dict(tx='a', action='begin'),
            dict(tx='a', action='write', key='k36', value=3916),
            dict(tx='b', action='begin'),
            dict(tx='b', action='read', key='k36'),
            dict(tx='a', action='rollback'),
            dict(tx='b', action='read', key='k36'),
        ]
        result = simulate(operations)
        self.assertEqual(result['metrics']['blocked'], 1)
        self.assertEqual(result['events'][-1]['value'], None)

    def test_case_3917(self):
        operations = [
            dict(tx='a', action='begin'),
            dict(tx='a', action='write', key='k37', value=3917),
            dict(tx='b', action='begin'),
            dict(tx='b', action='read', key='k37'),
            dict(tx='a', action='commit'),
            dict(tx='b', action='read', key='k37'),
        ]
        result = simulate(operations)
        self.assertEqual(result['metrics']['blocked'], 1)
        self.assertEqual(result['events'][-1]['value'], 3917)

    def test_case_3918(self):
        operations = [
            dict(tx='a', action='begin'),
            dict(tx='a', action='write', key='k38', value=3918),
            dict(tx='b', action='begin'),
            dict(tx='b', action='read', key='k38'),
            dict(tx='a', action='rollback'),
            dict(tx='b', action='read', key='k38'),
        ]
        result = simulate(operations)
        self.assertEqual(result['metrics']['blocked'], 1)
        self.assertEqual(result['events'][-1]['value'], None)

    def test_case_3919(self):
        operations = [
            dict(tx='a', action='begin'),
            dict(tx='a', action='write', key='k39', value=3919),
            dict(tx='b', action='begin'),
            dict(tx='b', action='read', key='k39'),
            dict(tx='a', action='commit'),
            dict(tx='b', action='read', key='k39'),
        ]
        result = simulate(operations)
        self.assertEqual(result['metrics']['blocked'], 1)
        self.assertEqual(result['events'][-1]['value'], 3919)

    def test_case_3920(self):
        operations = [
            dict(tx='a', action='begin'),
            dict(tx='a', action='write', key='k40', value=3920),
            dict(tx='b', action='begin'),
            dict(tx='b', action='read', key='k40'),
            dict(tx='a', action='rollback'),
            dict(tx='b', action='read', key='k40'),
        ]
        result = simulate(operations)
        self.assertEqual(result['metrics']['blocked'], 1)
        self.assertEqual(result['events'][-1]['value'], None)

    def test_case_3921(self):
        operations = [
            dict(tx='a', action='begin'),
            dict(tx='a', action='write', key='k41', value=3921),
            dict(tx='b', action='begin'),
            dict(tx='b', action='read', key='k41'),
            dict(tx='a', action='commit'),
            dict(tx='b', action='read', key='k41'),
        ]
        result = simulate(operations)
        self.assertEqual(result['metrics']['blocked'], 1)
        self.assertEqual(result['events'][-1]['value'], 3921)

    def test_case_3922(self):
        operations = [
            dict(tx='a', action='begin'),
            dict(tx='a', action='write', key='k42', value=3922),
            dict(tx='b', action='begin'),
            dict(tx='b', action='read', key='k42'),
            dict(tx='a', action='rollback'),
            dict(tx='b', action='read', key='k42'),
        ]
        result = simulate(operations)
        self.assertEqual(result['metrics']['blocked'], 1)
        self.assertEqual(result['events'][-1]['value'], None)

    def test_case_3923(self):
        operations = [
            dict(tx='a', action='begin'),
            dict(tx='a', action='write', key='k43', value=3923),
            dict(tx='b', action='begin'),
            dict(tx='b', action='read', key='k43'),
            dict(tx='a', action='commit'),
            dict(tx='b', action='read', key='k43'),
        ]
        result = simulate(operations)
        self.assertEqual(result['metrics']['blocked'], 1)
        self.assertEqual(result['events'][-1]['value'], 3923)

    def test_case_3924(self):
        operations = [
            dict(tx='a', action='begin'),
            dict(tx='a', action='write', key='k44', value=3924),
            dict(tx='b', action='begin'),
            dict(tx='b', action='read', key='k44'),
            dict(tx='a', action='rollback'),
            dict(tx='b', action='read', key='k44'),
        ]
        result = simulate(operations)
        self.assertEqual(result['metrics']['blocked'], 1)
        self.assertEqual(result['events'][-1]['value'], None)

    def test_case_3925(self):
        operations = [
            dict(tx='a', action='begin'),
            dict(tx='a', action='write', key='k45', value=3925),
            dict(tx='b', action='begin'),
            dict(tx='b', action='read', key='k45'),
            dict(tx='a', action='commit'),
            dict(tx='b', action='read', key='k45'),
        ]
        result = simulate(operations)
        self.assertEqual(result['metrics']['blocked'], 1)
        self.assertEqual(result['events'][-1]['value'], 3925)

    def test_case_3926(self):
        operations = [
            dict(tx='a', action='begin'),
            dict(tx='a', action='write', key='k46', value=3926),
            dict(tx='b', action='begin'),
            dict(tx='b', action='read', key='k46'),
            dict(tx='a', action='rollback'),
            dict(tx='b', action='read', key='k46'),
        ]
        result = simulate(operations)
        self.assertEqual(result['metrics']['blocked'], 1)
        self.assertEqual(result['events'][-1]['value'], None)

    def test_case_3927(self):
        operations = [
            dict(tx='a', action='begin'),
            dict(tx='a', action='write', key='k47', value=3927),
            dict(tx='b', action='begin'),
            dict(tx='b', action='read', key='k47'),
            dict(tx='a', action='commit'),
            dict(tx='b', action='read', key='k47'),
        ]
        result = simulate(operations)
        self.assertEqual(result['metrics']['blocked'], 1)
        self.assertEqual(result['events'][-1]['value'], 3927)

    def test_case_3928(self):
        operations = [
            dict(tx='a', action='begin'),
            dict(tx='a', action='write', key='k48', value=3928),
            dict(tx='b', action='begin'),
            dict(tx='b', action='read', key='k48'),
            dict(tx='a', action='rollback'),
            dict(tx='b', action='read', key='k48'),
        ]
        result = simulate(operations)
        self.assertEqual(result['metrics']['blocked'], 1)
        self.assertEqual(result['events'][-1]['value'], None)

    def test_case_3929(self):
        operations = [
            dict(tx='a', action='begin'),
            dict(tx='a', action='write', key='k49', value=3929),
            dict(tx='b', action='begin'),
            dict(tx='b', action='read', key='k49'),
            dict(tx='a', action='commit'),
            dict(tx='b', action='read', key='k49'),
        ]
        result = simulate(operations)
        self.assertEqual(result['metrics']['blocked'], 1)
        self.assertEqual(result['events'][-1]['value'], 3929)

    def test_case_3930(self):
        operations = [
            dict(tx='a', action='begin'),
            dict(tx='a', action='write', key='k50', value=3930),
            dict(tx='b', action='begin'),
            dict(tx='b', action='read', key='k50'),
            dict(tx='a', action='rollback'),
            dict(tx='b', action='read', key='k50'),
        ]
        result = simulate(operations)
        self.assertEqual(result['metrics']['blocked'], 1)
        self.assertEqual(result['events'][-1]['value'], None)

    def test_case_3931(self):
        operations = [
            dict(tx='a', action='begin'),
            dict(tx='a', action='write', key='k51', value=3931),
            dict(tx='b', action='begin'),
            dict(tx='b', action='read', key='k51'),
            dict(tx='a', action='commit'),
            dict(tx='b', action='read', key='k51'),
        ]
        result = simulate(operations)
        self.assertEqual(result['metrics']['blocked'], 1)
        self.assertEqual(result['events'][-1]['value'], 3931)

    def test_case_3932(self):
        operations = [
            dict(tx='a', action='begin'),
            dict(tx='a', action='write', key='k52', value=3932),
            dict(tx='b', action='begin'),
            dict(tx='b', action='read', key='k52'),
            dict(tx='a', action='rollback'),
            dict(tx='b', action='read', key='k52'),
        ]
        result = simulate(operations)
        self.assertEqual(result['metrics']['blocked'], 1)
        self.assertEqual(result['events'][-1]['value'], None)

    def test_case_3933(self):
        operations = [
            dict(tx='a', action='begin'),
            dict(tx='a', action='write', key='k53', value=3933),
            dict(tx='b', action='begin'),
            dict(tx='b', action='read', key='k53'),
            dict(tx='a', action='commit'),
            dict(tx='b', action='read', key='k53'),
        ]
        result = simulate(operations)
        self.assertEqual(result['metrics']['blocked'], 1)
        self.assertEqual(result['events'][-1]['value'], 3933)

    def test_case_3934(self):
        operations = [
            dict(tx='a', action='begin'),
            dict(tx='a', action='write', key='k54', value=3934),
            dict(tx='b', action='begin'),
            dict(tx='b', action='read', key='k54'),
            dict(tx='a', action='rollback'),
            dict(tx='b', action='read', key='k54'),
        ]
        result = simulate(operations)
        self.assertEqual(result['metrics']['blocked'], 1)
        self.assertEqual(result['events'][-1]['value'], None)

    def test_case_3935(self):
        operations = [
            dict(tx='a', action='begin'),
            dict(tx='a', action='write', key='k55', value=3935),
            dict(tx='b', action='begin'),
            dict(tx='b', action='read', key='k55'),
            dict(tx='a', action='commit'),
            dict(tx='b', action='read', key='k55'),
        ]
        result = simulate(operations)
        self.assertEqual(result['metrics']['blocked'], 1)
        self.assertEqual(result['events'][-1]['value'], 3935)

    def test_case_3936(self):
        operations = [
            dict(tx='a', action='begin'),
            dict(tx='a', action='write', key='k56', value=3936),
            dict(tx='b', action='begin'),
            dict(tx='b', action='read', key='k56'),
            dict(tx='a', action='rollback'),
            dict(tx='b', action='read', key='k56'),
        ]
        result = simulate(operations)
        self.assertEqual(result['metrics']['blocked'], 1)
        self.assertEqual(result['events'][-1]['value'], None)

    def test_case_3937(self):
        operations = [
            dict(tx='a', action='begin'),
            dict(tx='a', action='write', key='k57', value=3937),
            dict(tx='b', action='begin'),
            dict(tx='b', action='read', key='k57'),
            dict(tx='a', action='commit'),
            dict(tx='b', action='read', key='k57'),
        ]
        result = simulate(operations)
        self.assertEqual(result['metrics']['blocked'], 1)
        self.assertEqual(result['events'][-1]['value'], 3937)

    def test_case_3938(self):
        operations = [
            dict(tx='a', action='begin'),
            dict(tx='a', action='write', key='k58', value=3938),
            dict(tx='b', action='begin'),
            dict(tx='b', action='read', key='k58'),
            dict(tx='a', action='rollback'),
            dict(tx='b', action='read', key='k58'),
        ]
        result = simulate(operations)
        self.assertEqual(result['metrics']['blocked'], 1)
        self.assertEqual(result['events'][-1]['value'], None)

    def test_case_3939(self):
        operations = [
            dict(tx='a', action='begin'),
            dict(tx='a', action='write', key='k59', value=3939),
            dict(tx='b', action='begin'),
            dict(tx='b', action='read', key='k59'),
            dict(tx='a', action='commit'),
            dict(tx='b', action='read', key='k59'),
        ]
        result = simulate(operations)
        self.assertEqual(result['metrics']['blocked'], 1)
        self.assertEqual(result['events'][-1]['value'], 3939)

    def test_case_3940(self):
        operations = [
            dict(tx='a', action='begin'),
            dict(tx='a', action='write', key='k60', value=3940),
            dict(tx='b', action='begin'),
            dict(tx='b', action='read', key='k60'),
            dict(tx='a', action='rollback'),
            dict(tx='b', action='read', key='k60'),
        ]
        result = simulate(operations)
        self.assertEqual(result['metrics']['blocked'], 1)
        self.assertEqual(result['events'][-1]['value'], None)

    def test_case_3941(self):
        operations = [
            dict(tx='a', action='begin'),
            dict(tx='a', action='write', key='k61', value=3941),
            dict(tx='b', action='begin'),
            dict(tx='b', action='read', key='k61'),
            dict(tx='a', action='commit'),
            dict(tx='b', action='read', key='k61'),
        ]
        result = simulate(operations)
        self.assertEqual(result['metrics']['blocked'], 1)
        self.assertEqual(result['events'][-1]['value'], 3941)

    def test_case_3942(self):
        operations = [
            dict(tx='a', action='begin'),
            dict(tx='a', action='write', key='k62', value=3942),
            dict(tx='b', action='begin'),
            dict(tx='b', action='read', key='k62'),
            dict(tx='a', action='rollback'),
            dict(tx='b', action='read', key='k62'),
        ]
        result = simulate(operations)
        self.assertEqual(result['metrics']['blocked'], 1)
        self.assertEqual(result['events'][-1]['value'], None)

    def test_case_3943(self):
        operations = [
            dict(tx='a', action='begin'),
            dict(tx='a', action='write', key='k63', value=3943),
            dict(tx='b', action='begin'),
            dict(tx='b', action='read', key='k63'),
            dict(tx='a', action='commit'),
            dict(tx='b', action='read', key='k63'),
        ]
        result = simulate(operations)
        self.assertEqual(result['metrics']['blocked'], 1)
        self.assertEqual(result['events'][-1]['value'], 3943)

    def test_case_3944(self):
        operations = [
            dict(tx='a', action='begin'),
            dict(tx='a', action='write', key='k64', value=3944),
            dict(tx='b', action='begin'),
            dict(tx='b', action='read', key='k64'),
            dict(tx='a', action='rollback'),
            dict(tx='b', action='read', key='k64'),
        ]
        result = simulate(operations)
        self.assertEqual(result['metrics']['blocked'], 1)
        self.assertEqual(result['events'][-1]['value'], None)

    def test_case_3945(self):
        operations = [
            dict(tx='a', action='begin'),
            dict(tx='a', action='write', key='k65', value=3945),
            dict(tx='b', action='begin'),
            dict(tx='b', action='read', key='k65'),
            dict(tx='a', action='commit'),
            dict(tx='b', action='read', key='k65'),
        ]
        result = simulate(operations)
        self.assertEqual(result['metrics']['blocked'], 1)
        self.assertEqual(result['events'][-1]['value'], 3945)

    def test_case_3946(self):
        operations = [
            dict(tx='a', action='begin'),
            dict(tx='a', action='write', key='k66', value=3946),
            dict(tx='b', action='begin'),
            dict(tx='b', action='read', key='k66'),
            dict(tx='a', action='rollback'),
            dict(tx='b', action='read', key='k66'),
        ]
        result = simulate(operations)
        self.assertEqual(result['metrics']['blocked'], 1)
        self.assertEqual(result['events'][-1]['value'], None)

    def test_case_3947(self):
        operations = [
            dict(tx='a', action='begin'),
            dict(tx='a', action='write', key='k67', value=3947),
            dict(tx='b', action='begin'),
            dict(tx='b', action='read', key='k67'),
            dict(tx='a', action='commit'),
            dict(tx='b', action='read', key='k67'),
        ]
        result = simulate(operations)
        self.assertEqual(result['metrics']['blocked'], 1)
        self.assertEqual(result['events'][-1]['value'], 3947)

    def test_case_3948(self):
        operations = [
            dict(tx='a', action='begin'),
            dict(tx='a', action='write', key='k68', value=3948),
            dict(tx='b', action='begin'),
            dict(tx='b', action='read', key='k68'),
            dict(tx='a', action='rollback'),
            dict(tx='b', action='read', key='k68'),
        ]
        result = simulate(operations)
        self.assertEqual(result['metrics']['blocked'], 1)
        self.assertEqual(result['events'][-1]['value'], None)

    def test_case_3949(self):
        operations = [
            dict(tx='a', action='begin'),
            dict(tx='a', action='write', key='k69', value=3949),
            dict(tx='b', action='begin'),
            dict(tx='b', action='read', key='k69'),
            dict(tx='a', action='commit'),
            dict(tx='b', action='read', key='k69'),
        ]
        result = simulate(operations)
        self.assertEqual(result['metrics']['blocked'], 1)
        self.assertEqual(result['events'][-1]['value'], 3949)

    def test_case_3950(self):
        operations = [
            dict(tx='a', action='begin'),
            dict(tx='a', action='write', key='k70', value=3950),
            dict(tx='b', action='begin'),
            dict(tx='b', action='read', key='k70'),
            dict(tx='a', action='rollback'),
            dict(tx='b', action='read', key='k70'),
        ]
        result = simulate(operations)
        self.assertEqual(result['metrics']['blocked'], 1)
        self.assertEqual(result['events'][-1]['value'], None)

    def test_case_3951(self):
        operations = [
            dict(tx='a', action='begin'),
            dict(tx='a', action='write', key='k71', value=3951),
            dict(tx='b', action='begin'),
            dict(tx='b', action='read', key='k71'),
            dict(tx='a', action='commit'),
            dict(tx='b', action='read', key='k71'),
        ]
        result = simulate(operations)
        self.assertEqual(result['metrics']['blocked'], 1)
        self.assertEqual(result['events'][-1]['value'], 3951)

    def test_case_3952(self):
        operations = [
            dict(tx='a', action='begin'),
            dict(tx='a', action='write', key='k72', value=3952),
            dict(tx='b', action='begin'),
            dict(tx='b', action='read', key='k72'),
            dict(tx='a', action='rollback'),
            dict(tx='b', action='read', key='k72'),
        ]
        result = simulate(operations)
        self.assertEqual(result['metrics']['blocked'], 1)
        self.assertEqual(result['events'][-1]['value'], None)

    def test_case_3953(self):
        operations = [
            dict(tx='a', action='begin'),
            dict(tx='a', action='write', key='k73', value=3953),
            dict(tx='b', action='begin'),
            dict(tx='b', action='read', key='k73'),
            dict(tx='a', action='commit'),
            dict(tx='b', action='read', key='k73'),
        ]
        result = simulate(operations)
        self.assertEqual(result['metrics']['blocked'], 1)
        self.assertEqual(result['events'][-1]['value'], 3953)

    def test_case_3954(self):
        operations = [
            dict(tx='a', action='begin'),
            dict(tx='a', action='write', key='k74', value=3954),
            dict(tx='b', action='begin'),
            dict(tx='b', action='read', key='k74'),
            dict(tx='a', action='rollback'),
            dict(tx='b', action='read', key='k74'),
        ]
        result = simulate(operations)
        self.assertEqual(result['metrics']['blocked'], 1)
        self.assertEqual(result['events'][-1]['value'], None)

    def test_case_3955(self):
        operations = [
            dict(tx='a', action='begin'),
            dict(tx='a', action='write', key='k75', value=3955),
            dict(tx='b', action='begin'),
            dict(tx='b', action='read', key='k75'),
            dict(tx='a', action='commit'),
            dict(tx='b', action='read', key='k75'),
        ]
        result = simulate(operations)
        self.assertEqual(result['metrics']['blocked'], 1)
        self.assertEqual(result['events'][-1]['value'], 3955)

    def test_case_3956(self):
        operations = [
            dict(tx='a', action='begin'),
            dict(tx='a', action='write', key='k76', value=3956),
            dict(tx='b', action='begin'),
            dict(tx='b', action='read', key='k76'),
            dict(tx='a', action='rollback'),
            dict(tx='b', action='read', key='k76'),
        ]
        result = simulate(operations)
        self.assertEqual(result['metrics']['blocked'], 1)
        self.assertEqual(result['events'][-1]['value'], None)

    def test_case_3957(self):
        operations = [
            dict(tx='a', action='begin'),
            dict(tx='a', action='write', key='k77', value=3957),
            dict(tx='b', action='begin'),
            dict(tx='b', action='read', key='k77'),
            dict(tx='a', action='commit'),
            dict(tx='b', action='read', key='k77'),
        ]
        result = simulate(operations)
        self.assertEqual(result['metrics']['blocked'], 1)
        self.assertEqual(result['events'][-1]['value'], 3957)

    def test_case_3958(self):
        operations = [
            dict(tx='a', action='begin'),
            dict(tx='a', action='write', key='k78', value=3958),
            dict(tx='b', action='begin'),
            dict(tx='b', action='read', key='k78'),
            dict(tx='a', action='rollback'),
            dict(tx='b', action='read', key='k78'),
        ]
        result = simulate(operations)
        self.assertEqual(result['metrics']['blocked'], 1)
        self.assertEqual(result['events'][-1]['value'], None)

    def test_case_3959(self):
        operations = [
            dict(tx='a', action='begin'),
            dict(tx='a', action='write', key='k79', value=3959),
            dict(tx='b', action='begin'),
            dict(tx='b', action='read', key='k79'),
            dict(tx='a', action='commit'),
            dict(tx='b', action='read', key='k79'),
        ]
        result = simulate(operations)
        self.assertEqual(result['metrics']['blocked'], 1)
        self.assertEqual(result['events'][-1]['value'], 3959)

    def test_case_3960(self):
        operations = [
            dict(tx='a', action='begin'),
            dict(tx='a', action='write', key='k80', value=3960),
            dict(tx='b', action='begin'),
            dict(tx='b', action='read', key='k80'),
            dict(tx='a', action='rollback'),
            dict(tx='b', action='read', key='k80'),
        ]
        result = simulate(operations)
        self.assertEqual(result['metrics']['blocked'], 1)
        self.assertEqual(result['events'][-1]['value'], None)

    def test_case_3961(self):
        operations = [
            dict(tx='a', action='begin'),
            dict(tx='a', action='write', key='k81', value=3961),
            dict(tx='b', action='begin'),
            dict(tx='b', action='read', key='k81'),
            dict(tx='a', action='commit'),
            dict(tx='b', action='read', key='k81'),
        ]
        result = simulate(operations)
        self.assertEqual(result['metrics']['blocked'], 1)
        self.assertEqual(result['events'][-1]['value'], 3961)

    def test_case_3962(self):
        operations = [
            dict(tx='a', action='begin'),
            dict(tx='a', action='write', key='k82', value=3962),
            dict(tx='b', action='begin'),
            dict(tx='b', action='read', key='k82'),
            dict(tx='a', action='rollback'),
            dict(tx='b', action='read', key='k82'),
        ]
        result = simulate(operations)
        self.assertEqual(result['metrics']['blocked'], 1)
        self.assertEqual(result['events'][-1]['value'], None)

    def test_case_3963(self):
        operations = [
            dict(tx='a', action='begin'),
            dict(tx='a', action='write', key='k83', value=3963),
            dict(tx='b', action='begin'),
            dict(tx='b', action='read', key='k83'),
            dict(tx='a', action='commit'),
            dict(tx='b', action='read', key='k83'),
        ]
        result = simulate(operations)
        self.assertEqual(result['metrics']['blocked'], 1)
        self.assertEqual(result['events'][-1]['value'], 3963)

    def test_case_3964(self):
        operations = [
            dict(tx='a', action='begin'),
            dict(tx='a', action='write', key='k84', value=3964),
            dict(tx='b', action='begin'),
            dict(tx='b', action='read', key='k84'),
            dict(tx='a', action='rollback'),
            dict(tx='b', action='read', key='k84'),
        ]
        result = simulate(operations)
        self.assertEqual(result['metrics']['blocked'], 1)
        self.assertEqual(result['events'][-1]['value'], None)

    def test_case_3965(self):
        operations = [
            dict(tx='a', action='begin'),
            dict(tx='a', action='write', key='k85', value=3965),
            dict(tx='b', action='begin'),
            dict(tx='b', action='read', key='k85'),
            dict(tx='a', action='commit'),
            dict(tx='b', action='read', key='k85'),
        ]
        result = simulate(operations)
        self.assertEqual(result['metrics']['blocked'], 1)
        self.assertEqual(result['events'][-1]['value'], 3965)

    def test_case_3966(self):
        operations = [
            dict(tx='a', action='begin'),
            dict(tx='a', action='write', key='k86', value=3966),
            dict(tx='b', action='begin'),
            dict(tx='b', action='read', key='k86'),
            dict(tx='a', action='rollback'),
            dict(tx='b', action='read', key='k86'),
        ]
        result = simulate(operations)
        self.assertEqual(result['metrics']['blocked'], 1)
        self.assertEqual(result['events'][-1]['value'], None)

    def test_case_3967(self):
        operations = [
            dict(tx='a', action='begin'),
            dict(tx='a', action='write', key='k87', value=3967),
            dict(tx='b', action='begin'),
            dict(tx='b', action='read', key='k87'),
            dict(tx='a', action='commit'),
            dict(tx='b', action='read', key='k87'),
        ]
        result = simulate(operations)
        self.assertEqual(result['metrics']['blocked'], 1)
        self.assertEqual(result['events'][-1]['value'], 3967)

    def test_case_3968(self):
        operations = [
            dict(tx='a', action='begin'),
            dict(tx='a', action='write', key='k88', value=3968),
            dict(tx='b', action='begin'),
            dict(tx='b', action='read', key='k88'),
            dict(tx='a', action='rollback'),
            dict(tx='b', action='read', key='k88'),
        ]
        result = simulate(operations)
        self.assertEqual(result['metrics']['blocked'], 1)
        self.assertEqual(result['events'][-1]['value'], None)

    def test_case_3969(self):
        operations = [
            dict(tx='a', action='begin'),
            dict(tx='a', action='write', key='k89', value=3969),
            dict(tx='b', action='begin'),
            dict(tx='b', action='read', key='k89'),
            dict(tx='a', action='commit'),
            dict(tx='b', action='read', key='k89'),
        ]
        result = simulate(operations)
        self.assertEqual(result['metrics']['blocked'], 1)
        self.assertEqual(result['events'][-1]['value'], 3969)

    def test_case_3970(self):
        operations = [
            dict(tx='a', action='begin'),
            dict(tx='a', action='write', key='k90', value=3970),
            dict(tx='b', action='begin'),
            dict(tx='b', action='read', key='k90'),
            dict(tx='a', action='rollback'),
            dict(tx='b', action='read', key='k90'),
        ]
        result = simulate(operations)
        self.assertEqual(result['metrics']['blocked'], 1)
        self.assertEqual(result['events'][-1]['value'], None)

    def test_case_3971(self):
        operations = [
            dict(tx='a', action='begin'),
            dict(tx='a', action='write', key='k91', value=3971),
            dict(tx='b', action='begin'),
            dict(tx='b', action='read', key='k91'),
            dict(tx='a', action='commit'),
            dict(tx='b', action='read', key='k91'),
        ]
        result = simulate(operations)
        self.assertEqual(result['metrics']['blocked'], 1)
        self.assertEqual(result['events'][-1]['value'], 3971)

    def test_case_3972(self):
        operations = [
            dict(tx='a', action='begin'),
            dict(tx='a', action='write', key='k92', value=3972),
            dict(tx='b', action='begin'),
            dict(tx='b', action='read', key='k92'),
            dict(tx='a', action='rollback'),
            dict(tx='b', action='read', key='k92'),
        ]
        result = simulate(operations)
        self.assertEqual(result['metrics']['blocked'], 1)
        self.assertEqual(result['events'][-1]['value'], None)

    def test_case_3973(self):
        operations = [
            dict(tx='a', action='begin'),
            dict(tx='a', action='write', key='k93', value=3973),
            dict(tx='b', action='begin'),
            dict(tx='b', action='read', key='k93'),
            dict(tx='a', action='commit'),
            dict(tx='b', action='read', key='k93'),
        ]
        result = simulate(operations)
        self.assertEqual(result['metrics']['blocked'], 1)
        self.assertEqual(result['events'][-1]['value'], 3973)

    def test_case_3974(self):
        operations = [
            dict(tx='a', action='begin'),
            dict(tx='a', action='write', key='k94', value=3974),
            dict(tx='b', action='begin'),
            dict(tx='b', action='read', key='k94'),
            dict(tx='a', action='rollback'),
            dict(tx='b', action='read', key='k94'),
        ]
        result = simulate(operations)
        self.assertEqual(result['metrics']['blocked'], 1)
        self.assertEqual(result['events'][-1]['value'], None)

    def test_case_3975(self):
        operations = [
            dict(tx='a', action='begin'),
            dict(tx='a', action='write', key='k95', value=3975),
            dict(tx='b', action='begin'),
            dict(tx='b', action='read', key='k95'),
            dict(tx='a', action='commit'),
            dict(tx='b', action='read', key='k95'),
        ]
        result = simulate(operations)
        self.assertEqual(result['metrics']['blocked'], 1)
        self.assertEqual(result['events'][-1]['value'], 3975)

    def test_case_3976(self):
        operations = [
            dict(tx='a', action='begin'),
            dict(tx='a', action='write', key='k96', value=3976),
            dict(tx='b', action='begin'),
            dict(tx='b', action='read', key='k96'),
            dict(tx='a', action='rollback'),
            dict(tx='b', action='read', key='k96'),
        ]
        result = simulate(operations)
        self.assertEqual(result['metrics']['blocked'], 1)
        self.assertEqual(result['events'][-1]['value'], None)

    def test_case_3977(self):
        operations = [
            dict(tx='a', action='begin'),
            dict(tx='a', action='write', key='k0', value=3977),
            dict(tx='b', action='begin'),
            dict(tx='b', action='read', key='k0'),
            dict(tx='a', action='commit'),
            dict(tx='b', action='read', key='k0'),
        ]
        result = simulate(operations)
        self.assertEqual(result['metrics']['blocked'], 1)
        self.assertEqual(result['events'][-1]['value'], 3977)

    def test_case_3978(self):
        operations = [
            dict(tx='a', action='begin'),
            dict(tx='a', action='write', key='k1', value=3978),
            dict(tx='b', action='begin'),
            dict(tx='b', action='read', key='k1'),
            dict(tx='a', action='rollback'),
            dict(tx='b', action='read', key='k1'),
        ]
        result = simulate(operations)
        self.assertEqual(result['metrics']['blocked'], 1)
        self.assertEqual(result['events'][-1]['value'], None)

    def test_case_3979(self):
        operations = [
            dict(tx='a', action='begin'),
            dict(tx='a', action='write', key='k2', value=3979),
            dict(tx='b', action='begin'),
            dict(tx='b', action='read', key='k2'),
            dict(tx='a', action='commit'),
            dict(tx='b', action='read', key='k2'),
        ]
        result = simulate(operations)
        self.assertEqual(result['metrics']['blocked'], 1)
        self.assertEqual(result['events'][-1]['value'], 3979)

    def test_case_3980(self):
        operations = [
            dict(tx='a', action='begin'),
            dict(tx='a', action='write', key='k3', value=3980),
            dict(tx='b', action='begin'),
            dict(tx='b', action='read', key='k3'),
            dict(tx='a', action='rollback'),
            dict(tx='b', action='read', key='k3'),
        ]
        result = simulate(operations)
        self.assertEqual(result['metrics']['blocked'], 1)
        self.assertEqual(result['events'][-1]['value'], None)

    def test_case_3981(self):
        operations = [
            dict(tx='a', action='begin'),
            dict(tx='a', action='write', key='k4', value=3981),
            dict(tx='b', action='begin'),
            dict(tx='b', action='read', key='k4'),
            dict(tx='a', action='commit'),
            dict(tx='b', action='read', key='k4'),
        ]
        result = simulate(operations)
        self.assertEqual(result['metrics']['blocked'], 1)
        self.assertEqual(result['events'][-1]['value'], 3981)

    def test_case_3982(self):
        operations = [
            dict(tx='a', action='begin'),
            dict(tx='a', action='write', key='k5', value=3982),
            dict(tx='b', action='begin'),
            dict(tx='b', action='read', key='k5'),
            dict(tx='a', action='rollback'),
            dict(tx='b', action='read', key='k5'),
        ]
        result = simulate(operations)
        self.assertEqual(result['metrics']['blocked'], 1)
        self.assertEqual(result['events'][-1]['value'], None)

    def test_case_3983(self):
        operations = [
            dict(tx='a', action='begin'),
            dict(tx='a', action='write', key='k6', value=3983),
            dict(tx='b', action='begin'),
            dict(tx='b', action='read', key='k6'),
            dict(tx='a', action='commit'),
            dict(tx='b', action='read', key='k6'),
        ]
        result = simulate(operations)
        self.assertEqual(result['metrics']['blocked'], 1)
        self.assertEqual(result['events'][-1]['value'], 3983)

    def test_case_3984(self):
        operations = [
            dict(tx='a', action='begin'),
            dict(tx='a', action='write', key='k7', value=3984),
            dict(tx='b', action='begin'),
            dict(tx='b', action='read', key='k7'),
            dict(tx='a', action='rollback'),
            dict(tx='b', action='read', key='k7'),
        ]
        result = simulate(operations)
        self.assertEqual(result['metrics']['blocked'], 1)
        self.assertEqual(result['events'][-1]['value'], None)

    def test_case_3985(self):
        operations = [
            dict(tx='a', action='begin'),
            dict(tx='a', action='write', key='k8', value=3985),
            dict(tx='b', action='begin'),
            dict(tx='b', action='read', key='k8'),
            dict(tx='a', action='commit'),
            dict(tx='b', action='read', key='k8'),
        ]
        result = simulate(operations)
        self.assertEqual(result['metrics']['blocked'], 1)
        self.assertEqual(result['events'][-1]['value'], 3985)

    def test_case_3986(self):
        operations = [
            dict(tx='a', action='begin'),
            dict(tx='a', action='write', key='k9', value=3986),
            dict(tx='b', action='begin'),
            dict(tx='b', action='read', key='k9'),
            dict(tx='a', action='rollback'),
            dict(tx='b', action='read', key='k9'),
        ]
        result = simulate(operations)
        self.assertEqual(result['metrics']['blocked'], 1)
        self.assertEqual(result['events'][-1]['value'], None)

    def test_case_3987(self):
        operations = [
            dict(tx='a', action='begin'),
            dict(tx='a', action='write', key='k10', value=3987),
            dict(tx='b', action='begin'),
            dict(tx='b', action='read', key='k10'),
            dict(tx='a', action='commit'),
            dict(tx='b', action='read', key='k10'),
        ]
        result = simulate(operations)
        self.assertEqual(result['metrics']['blocked'], 1)
        self.assertEqual(result['events'][-1]['value'], 3987)

    def test_case_3988(self):
        operations = [
            dict(tx='a', action='begin'),
            dict(tx='a', action='write', key='k11', value=3988),
            dict(tx='b', action='begin'),
            dict(tx='b', action='read', key='k11'),
            dict(tx='a', action='rollback'),
            dict(tx='b', action='read', key='k11'),
        ]
        result = simulate(operations)
        self.assertEqual(result['metrics']['blocked'], 1)
        self.assertEqual(result['events'][-1]['value'], None)

    def test_case_3989(self):
        operations = [
            dict(tx='a', action='begin'),
            dict(tx='a', action='write', key='k12', value=3989),
            dict(tx='b', action='begin'),
            dict(tx='b', action='read', key='k12'),
            dict(tx='a', action='commit'),
            dict(tx='b', action='read', key='k12'),
        ]
        result = simulate(operations)
        self.assertEqual(result['metrics']['blocked'], 1)
        self.assertEqual(result['events'][-1]['value'], 3989)

    def test_case_3990(self):
        operations = [
            dict(tx='a', action='begin'),
            dict(tx='a', action='write', key='k13', value=3990),
            dict(tx='b', action='begin'),
            dict(tx='b', action='read', key='k13'),
            dict(tx='a', action='rollback'),
            dict(tx='b', action='read', key='k13'),
        ]
        result = simulate(operations)
        self.assertEqual(result['metrics']['blocked'], 1)
        self.assertEqual(result['events'][-1]['value'], None)

    def test_case_3991(self):
        operations = [
            dict(tx='a', action='begin'),
            dict(tx='a', action='write', key='k14', value=3991),
            dict(tx='b', action='begin'),
            dict(tx='b', action='read', key='k14'),
            dict(tx='a', action='commit'),
            dict(tx='b', action='read', key='k14'),
        ]
        result = simulate(operations)
        self.assertEqual(result['metrics']['blocked'], 1)
        self.assertEqual(result['events'][-1]['value'], 3991)

    def test_case_3992(self):
        operations = [
            dict(tx='a', action='begin'),
            dict(tx='a', action='write', key='k15', value=3992),
            dict(tx='b', action='begin'),
            dict(tx='b', action='read', key='k15'),
            dict(tx='a', action='rollback'),
            dict(tx='b', action='read', key='k15'),
        ]
        result = simulate(operations)
        self.assertEqual(result['metrics']['blocked'], 1)
        self.assertEqual(result['events'][-1]['value'], None)

    def test_case_3993(self):
        operations = [
            dict(tx='a', action='begin'),
            dict(tx='a', action='write', key='k16', value=3993),
            dict(tx='b', action='begin'),
            dict(tx='b', action='read', key='k16'),
            dict(tx='a', action='commit'),
            dict(tx='b', action='read', key='k16'),
        ]
        result = simulate(operations)
        self.assertEqual(result['metrics']['blocked'], 1)
        self.assertEqual(result['events'][-1]['value'], 3993)

    def test_case_3994(self):
        operations = [
            dict(tx='a', action='begin'),
            dict(tx='a', action='write', key='k17', value=3994),
            dict(tx='b', action='begin'),
            dict(tx='b', action='read', key='k17'),
            dict(tx='a', action='rollback'),
            dict(tx='b', action='read', key='k17'),
        ]
        result = simulate(operations)
        self.assertEqual(result['metrics']['blocked'], 1)
        self.assertEqual(result['events'][-1]['value'], None)

    def test_case_3995(self):
        operations = [
            dict(tx='a', action='begin'),
            dict(tx='a', action='write', key='k18', value=3995),
            dict(tx='b', action='begin'),
            dict(tx='b', action='read', key='k18'),
            dict(tx='a', action='commit'),
            dict(tx='b', action='read', key='k18'),
        ]
        result = simulate(operations)
        self.assertEqual(result['metrics']['blocked'], 1)
        self.assertEqual(result['events'][-1]['value'], 3995)

    def test_case_3996(self):
        operations = [
            dict(tx='a', action='begin'),
            dict(tx='a', action='write', key='k19', value=3996),
            dict(tx='b', action='begin'),
            dict(tx='b', action='read', key='k19'),
            dict(tx='a', action='rollback'),
            dict(tx='b', action='read', key='k19'),
        ]
        result = simulate(operations)
        self.assertEqual(result['metrics']['blocked'], 1)
        self.assertEqual(result['events'][-1]['value'], None)

    def test_case_3997(self):
        operations = [
            dict(tx='a', action='begin'),
            dict(tx='a', action='write', key='k20', value=3997),
            dict(tx='b', action='begin'),
            dict(tx='b', action='read', key='k20'),
            dict(tx='a', action='commit'),
            dict(tx='b', action='read', key='k20'),
        ]
        result = simulate(operations)
        self.assertEqual(result['metrics']['blocked'], 1)
        self.assertEqual(result['events'][-1]['value'], 3997)

    def test_case_3998(self):
        operations = [
            dict(tx='a', action='begin'),
            dict(tx='a', action='write', key='k21', value=3998),
            dict(tx='b', action='begin'),
            dict(tx='b', action='read', key='k21'),
            dict(tx='a', action='rollback'),
            dict(tx='b', action='read', key='k21'),
        ]
        result = simulate(operations)
        self.assertEqual(result['metrics']['blocked'], 1)
        self.assertEqual(result['events'][-1]['value'], None)

    def test_case_3999(self):
        operations = [
            dict(tx='a', action='begin'),
            dict(tx='a', action='write', key='k22', value=3999),
            dict(tx='b', action='begin'),
            dict(tx='b', action='read', key='k22'),
            dict(tx='a', action='commit'),
            dict(tx='b', action='read', key='k22'),
        ]
        result = simulate(operations)
        self.assertEqual(result['metrics']['blocked'], 1)
        self.assertEqual(result['events'][-1]['value'], 3999)

