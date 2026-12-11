#!/usr/bin/python3
# -*- coding: utf-8 -*-

"""Blog post resources for the mobile app embed.

ViewApp and FormApp are the single-row list and the read-only reader a mobile
page asks for with viewResource='ViewApp' / formResource='FormApp'. Today they
are consumed by the gnrcomm instance package (Publications -> Blog posts), but
they live here, next to their social.post twin, so any other context embedding
blog posts in an app can use them too.
"""

from gnr.web.gnrbaseclasses import BaseComponent


class ViewApp(BaseComponent):

    def th_hiddencolumns(self):
        return '$date,$time,$title'

    def th_struct(self, struct):
        r = struct.view().rows()
        r.cell('post_template', width='auto', rowTemplate="""<div style='display:flex;align-items:center;padding-top:5px;padding-bottom:5px;width:100%'>
                                                                    <div style='font-size:0.9em;margin-right:5px'>$date</div>
                                                                    <div>$title</div>
                                                                </div>""")

    def th_condition(self):
        return dict(condition='$published IS TRUE')

    def th_order(self):
        return 'date:d'


class FormApp(BaseComponent):

    def th_form(self, form):
        pane = form.center.contentPane(datapath='.record.@content_id',
                                       overflow='auto', padding='20px')
        pane.div(innerHTML='^.html', _class='selectable')

    def th_options(self):
        return dict(modal='navigation', showtoolbar=False)
