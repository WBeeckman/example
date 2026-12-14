import matplotlib.pyplot as plt
import numpy as np
from shiny import App, render, ui

app_ui = ui.page_sidebar(
    ui.sidebar(
        ui.input_slider("n", "Number of observations", min=10, max=1000, value=200),
        ui.input_slider("bins", "Number of bins", min=5, max=50, value=20),
        ui.input_select(
            "color",
            "Bar color",
            {"steelblue": "Blue", "seagreen": "Green", "indianred": "Red"},
        ),
    ),
    ui.card(
        ui.card_header("Histogram of a normal sample"),
        ui.output_plot("hist"),
    ),
    ui.card(
        ui.card_header("Summary statistics"),
        ui.output_text_verbatim("summary"),
    ),
    title="Basic Shiny app (Shinylive)",
)


def server(input, output, session):
    def sample():
        rng = np.random.default_rng(42)
        return rng.normal(size=input.n())

    @render.plot
    def hist():
        fig, ax = plt.subplots()
        ax.hist(sample(), bins=input.bins(), color=input.color(), edgecolor="white")
        ax.set_xlabel("Value")
        ax.set_ylabel("Count")
        return fig

    @render.text
    def summary():
        x = sample()
        return (
            f"n      = {len(x)}\n"
            f"mean   = {x.mean():.3f}\n"
            f"sd     = {x.std(ddof=1):.3f}\n"
            f"min    = {x.min():.3f}\n"
            f"max    = {x.max():.3f}"
        )


app = App(app_ui, server)
