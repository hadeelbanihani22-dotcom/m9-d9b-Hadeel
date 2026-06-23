"""Learner-written tests for queries/warmups.py."""

from queries.warmups import (
    q1_list_recipes,
    q2_filter_by_cuisine,
    q3_subclass_traversal,
)


def test_q1_list_recipes_returns_all_five(driver):
    cypher = q1_list_recipes()

    with driver.session() as session:
        rows = [record["name"] for record in session.run(cypher)]

    assert len(rows) == 5
    assert all(isinstance(name, str) for name in rows)


def test_q3_traversal_picks_up_subclasses(driver):
    q2_cypher, q2_params = q2_filter_by_cuisine("Chinese")
    q3_cypher, q3_params = q3_subclass_traversal("Chinese")

    with driver.session() as session:
        direct_chinese = {record["name"] for record in session.run(q2_cypher, q2_params)}
        chinese_with_subclasses = {
            record["name"] for record in session.run(q3_cypher, q3_params)
        }

    assert direct_chinese.issubset(chinese_with_subclasses)
    assert len(chinese_with_subclasses) > len(direct_chinese)