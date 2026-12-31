#!/usr/bin/env bash
set -e
pytest --html=report_run_1.html --self-contained-html
pytest --html=report_run_2.html --self-contained-html
