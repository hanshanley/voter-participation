from scripts import switching_national_exit as ex


def test_exit_cells_harmonize_labels_dedupe_repeats_and_pool_men_and_women():
    rows22 = [('Age', '65 or over', 29.0, 43, 56), ('Age', '65 or over', 29.0, 43, 56), ('Age', '18-44', 32.0, 53, 44),
              ('Sex by race', 'White men', 35.0, 30, 70), ('Sex by race', 'White women', 39.0, 40, 60),
              ('Education by race', 'White college graduates', 33.0, 53, 46)]
    rows26 = [('Gender by race', 'White men', 34.0, 44, 54), ('Gender by race', 'White women', 39.0, 55, 43),
              ('Education by race', 'White voters, college graduates', 35.0, 63, 36), ('Age', '45+', 70.0, 46, 52)]
    c22 = {spec:(share, dem) for _, spec, share, dem in ex.group_cells(rows22)}
    c26 = {spec:(share, dem) for _, spec, share, dem in ex.group_cells(rows26)}
    old = (None, None, ('65+',)); white = (('WHITE',), None, None); white_college = (('WHITE',), ('COLLEGE',), None)
    assert abs(c22[old][0] - 0.29) < 1e-9
    assert abs(c22[white][0] - 0.74) < 1e-9 and abs(c22[white][1] - (35 * 0.3 + 39 * 0.4) / 74) < 1e-9
    assert white_college in c22 and white_college in c26 and len(c26) == 2
