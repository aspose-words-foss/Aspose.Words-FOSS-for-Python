"""The bridge between the port and the FOSS writers/readers: what the port's Document does for DOC, PDF and Markdown
(routing), the DOCX gateway for binary DOC (gateway), the port model -> LDM projection (prerender) and the save entry
points (api). The port's ``Document.__init__`` / ``save`` call ``routing``.
"""
