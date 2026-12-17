---
layout: default
title: Seditaire - Klondike Solitaire in sed
---

{%- capture readme -%}
{% include seditaire/README.md %}
{%- endcapture -%}
{%- comment -%}
    If monospace, replace the demo image with HTML code. We assume that there
    is only one paragraph present in the document.
{%- endcomment -%}
{%- if site.mono -%}
{%- capture seditaire-pixels -%}
{% include seditaire-pixels.html %}
{%- endcapture -%}
{%- assign nodes = readme | split: "<p " -%}
{%- assign last_nodes = nodes[1] | split: "</p>" | shift -%}
{%- capture readme -%}
{{ nodes[0] }}
{% include seditaire-pixels.html %}
{{ last_nodes[0] }}
{%- endcapture -%}
{%- endif -%}
{%- comment -%}
    * We remove the first two (nonempty) lines to get a better page title
    * Temporary patch for the Rouge highlighter bug: replace `:` with `: `
{%- endcomment -%}
{{
    readme
    | replace: ":", ": "
    | replace: ": /", ":/"
    | replace: '"/', '"https://raw.githubusercontent.com/th-rtyf-re/seditaire/main/'
    | replace: '(/', '(https://github.com/th-rtyf-re/seditaire/blob/main/'
    | lstrip
    | newline_to_br
    | split: '<br />'
    | shift
    | shift
}}