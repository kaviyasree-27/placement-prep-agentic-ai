from langgraph.graph import StateGraph

from src.graph.state import PlacementState

from src.agents.domain_classifier import (
    classify_domain
)

from src.agents.assessment_agent import (
    assess_student
)

from src.agents.planning_agent import (
    generate_plan
)


def classify_node(state):

    domain = classify_domain(
        state["user_input"]
    )

    return {
        "domain": domain
    }


def assessment_node(state):

    assessment = assess_student(
        state["user_input"],
        state["domain"]
    )

    return {
        "assessment": assessment
    }


def planner_node(state):

    plan = generate_plan(
        state["assessment"],
        state["domain"]
    )

    return {
        "study_plan": plan
    }


def build_graph():

    workflow = StateGraph(
        PlacementState
    )

    workflow.add_node(
        "classifier",
        classify_node
    )

    workflow.add_node(
        "assessment",
        assessment_node
    )

    workflow.add_node(
        "planner",
        planner_node
    )

    workflow.set_entry_point(
        "classifier"
    )

    workflow.add_edge(
        "classifier",
        "assessment"
    )

    workflow.add_edge(
        "assessment",
        "planner"
    )

    return workflow.compile()