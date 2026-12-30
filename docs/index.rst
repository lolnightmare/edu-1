edu-1
=====

CDN asset distribution files served through godmode.

What is in this repository
--------------------------

* assets/vNNNN/ holds each published asset version, with app.html and aeos-v4.html inside each one.
* public/ and dist/ hold the built files.
* links/ holds the shared link files.

Versioning
----------

Each change gets a new assets/vNNNN folder. Keep the old folders so old links keep working.

Building these docs
-------------------

The docs build on Read the Docs with Sphinx. The settings live in .readthedocs.yaml and docs/conf.py. On every build, docs/links.rst is made from the html files in assets/.

.. toctree::
   :maxdepth: 1

   links
