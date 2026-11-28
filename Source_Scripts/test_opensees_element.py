from openseespy.opensees import *
variants = [
    ("6+transf", lambda: element('elasticBeamColumn', 1, 1, 2, 0.16, 2.2e10, 9.1e9, 0.00426, 0.00213, 0.00213, 1)),
    ("5+transf", lambda: element('elasticBeamColumn', 1, 1, 2, 0.16, 2.2e10, 0.00213, 0.00213, 0.00426, 1)),
    ("section+transf", lambda: (section('Elastic', 1, 2.2e10, 0.16, 0.00213, 0.00213, 9.1e9, 0.00426),
                                element('elasticBeamColumn', 1, 1, 2, 1, 1))),
]
for name, fn in variants:
    wipe()
    model('basic', '-ndm', 3, '-ndf', 6)
    node(1,0,0,0); node(2,0,0,3)
    fix(1,1,1,1,1,1,1)
    geomTransf('Linear', 1, 0.0, 1.0, 0.0)
    try:
        fn()
        print(name, "OK")
    except Exception as e:
        print(name, "FAIL", e)
