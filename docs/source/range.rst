#####
Range
#####

.. autofunction:: parsenvy.parsenvy.range


Usage
-----

.. code-block:: shell

    export PAGE_RANGE=13,42

.. code-block:: python

    >>> import parsenvy
    >>> parsenvy.range('PAGE_RANGE')
    range(13, 42)

The range includes page 13 and ends at page 41. Only the start and stop
values are accepted. The step is always 1.
