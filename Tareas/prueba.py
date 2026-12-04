import marimo
__generated_whih = "0.23.1"
app = marimo.App(width = "medium")

@app.cell
def _():
    import marimo as mo
    return (mo, )

@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    #Proba
    """)
    return

@app.cell
def _():
    a = 5
    return (a, )

app.cell(hide_code = True)
def _(a, mo):
    