---
layout: default
title: Seditaire - Klondike Solitaire in sed
---

{%- capture readme -%}
{% include seditaire/README.md %}
{%- endcapture -%}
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