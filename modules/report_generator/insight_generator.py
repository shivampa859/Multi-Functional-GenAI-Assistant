
import json
import pandas as pd

from core.chains import create_chain, run_chain
from core.prompt_manager import get_report_generator_prompt


def get_insight_generation_chain():
    system_prompt, human_prompt = get_report_generator_prompt()

    return create_chain(
        system_prompt=system_prompt,
        human_prompt=human_prompt,
        temperature=0.3,
        max_output_tokens=4096
    )


def convert_to_serializable(value):
    if isinstance(value, pd.DataFrame):
        return value.to_dict(orient="index")

    if isinstance(value, pd.Series):
        return value.to_dict()

    if hasattr(value, "item"):
        return value.item()

    if isinstance(value, dict):
        return {
            str(key): convert_to_serializable(item)
            for key, item in value.items()
        }

    if isinstance(value, (list, tuple)):
        return [convert_to_serializable(item) for item in value]

    return value


def prepare_dataset_overview(dataset_overview):
    return json.dumps(
        convert_to_serializable(dataset_overview),
        indent=2,
        default=str
    )


def prepare_statistical_analysis(statistical_analysis):
    return json.dumps(
        convert_to_serializable(statistical_analysis),
        indent=2,
        default=str
    )


def generate_data_insights(
    dataset_overview,
    statistical_analysis
):
    if not dataset_overview:
        raise ValueError("Dataset overview cannot be empty.")

    if not statistical_analysis:
        raise ValueError("Statistical analysis cannot be empty.")

    overview_text = prepare_dataset_overview(dataset_overview)
    statistics_text = prepare_statistical_analysis(statistical_analysis)

    chain = get_insight_generation_chain()

    insights = run_chain(
        chain,
        {
            "dataset_overview": overview_text,
            "statistical_analysis": statistics_text,
            "data_insights": ""
        }
    )

    return insights


def generate_complete_report_insights(analysis_results):
    if not analysis_results:
        raise ValueError("Analysis results cannot be empty.")

    dataset_overview = analysis_results.get("dataset_overview")
    statistical_analysis = analysis_results.get("statistical_analysis")

    if dataset_overview is None or statistical_analysis is None:
        raise ValueError(
            "Analysis results must contain dataset_overview and statistical_analysis."
        )

    insights = generate_data_insights(
        dataset_overview=dataset_overview,
        statistical_analysis=statistical_analysis
    )

    return {
        "dataset_overview": dataset_overview,
        "statistical_analysis": statistical_analysis,
        "data_insights": insights
    }
