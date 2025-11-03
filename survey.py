#!/bin/python3
# spacetraders-client
# Copyright (C) 2025  LumenLuminis
# SPDX-License-Identifier: GPL-3.0-or-later


class Survey:

    def __init__(self, surv_json):
        if surv_json["data"] != []:
            self.surveys = surv.json["data"]["surveys"]
