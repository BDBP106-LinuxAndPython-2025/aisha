#!/bin/bash

mass=1

c=299792458

echo "calculate E=mc^2 for m=1 kg and c=299792458 m/s"

bc << EOF
scale=5
$mass * ($c * $c)
EOF
