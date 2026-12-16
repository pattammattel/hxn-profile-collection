print(f"Loading {__file__!r} ...")

from ophyd import (EpicsMotor, Component as Cpt,
                   MotorBundle, Device)
from hxntools.detectors.trigger_mixins import HxnModalBase

import time

class HxnFastShutter(HxnModalBase, Device):
    request_open = Cpt(EpicsSignal, '')

    def __init__(self, prefix, **kwargs):
        super().__init__(prefix, **kwargs)
        self.stage_sigs[self.request_open] = 1
        self.mode_settings.triggers.put([])

    def stage(self):
        print('** Opening fast shutter **')
        super().stage()

    def unstage(self):
        print('** Closing fast shutter **')
        super().unstage()


fs = HxnFastShutter('XF:03IDC-ES{Zeb:2}:SOFT_IN:B0', name='fs')

class HxnSlowShutter(HxnModalBase, Device):
    opn = Cpt(EpicsSignal, ':Opn-Cmd')
    cls = Cpt(EpicsSignal, ':Cls-Cmd')

    def __init__(self, prefix, **kwargs):
        super().__init__(prefix, **kwargs)

    def stage(self):
        self.opn.put(1)
        time.sleep(2)

    def unstage(self):
        self.cls.put(1)
        time.sleep(2)

bshutter = HxnSlowShutter('XF:03IDB-PPS{PSh}Cmd', name = 'bshutter')




class HxnSSAperture(MotorBundle):
    hgap = Cpt(EpicsMotor, '-Ax:XAp}Mtr')
    vgap = Cpt(EpicsMotor, '-Ax:YAp}Mtr')
    hcen = Cpt(EpicsMotor, '-Ax:X}Mtr')
    vcen = Cpt(EpicsMotor, '-Ax:Y}Mtr')


ssa1 = HxnSSAperture('XF:03IDB-OP{Slt:SSA1', name='ssa1')
ssa2 = HxnSSAperture('XF:03IDC-OP{Slt:SSA2', name='ssa2')

bpm6_y = EpicsMotor('XF:03IDB-OP{BPM:6-Ax:Y}Mtr', name='bpm6_y')

# idb_m1 = EpicsMotor('XF:03IDB-OP{Slt:SSA1-Ax:6}Mtr', name='idb_m1')
# idb_m2 = EpicsMotor('XF:03IDB-OP{Slt:SSA1-Ax:7}Mtr', name='idb_m2')
# idb_m3 = EpicsMotor('XF:03IDB-OP{Slt:SSA1-Ax:8}Mtr', name='idb_m3')

s3 = HxnSlitA('XF:03IDC-OP{Slt:3', name='s3')


class HxnTurboPmacController(MotorBundle):
    m1 = Cpt(EpicsMotor, '-Ax:1}Mtr')
    m2 = Cpt(EpicsMotor, '-Ax:2}Mtr')
    m3 = Cpt(EpicsMotor, '-Ax:3}Mtr')
    m4 = Cpt(EpicsMotor, '-Ax:4}Mtr')
    m5 = Cpt(EpicsMotor, '-Ax:5}Mtr')
    m6 = Cpt(EpicsMotor, '-Ax:6}Mtr')
    m7 = Cpt(EpicsMotor, '-Ax:7}Mtr')
    m8 = Cpt(EpicsMotor, '-Ax:8}Mtr')


# Unpopulated motor controllers:
mc2 = HxnTurboPmacController('XF:03IDC-ES{MC:2', name='mc2')
mc3 = HxnTurboPmacController('XF:03IDC-ES{MC:3', name='mc3')
mc4 = HxnTurboPmacController('XF:03IDC-ES{MC:4', name='mc4')


class HxnSlitB(MotorBundle):
    '''HXN slit device, with X/Y/Z/top'''
    vgap = Cpt(EpicsMotor, '-Ax:X}Mtr')
    vcen = Cpt(EpicsMotor, '-Ax:Y}Mtr')
    hgap = Cpt(EpicsMotor, '-Ax:Z}Mtr')
    hcen = Cpt(EpicsMotor, '-Ax:Top}Mtr')


s4 = HxnSlitB('XF:03IDC-ES{Slt:4', name='s4')

# mc6_m5 = EpicsMotor('XF:03IDC-ES{MC:6-Ax:5}Mtr', name='mc6_m5')
# mc6_m6 = EpicsMotor('XF:03IDC-ES{MC:6-Ax:6}Mtr', name='mc6_m6')
# mc6_m7 = EpicsMotor('XF:03IDC-ES{MC:6-Ax:7}Mtr', name='mc6_m7')

bpm7_y = EpicsMotor('XF:03IDC-ES{BPM:7-Ax:Y}Mtr', name='bpm7_y')

mc7 = HxnTurboPmacController('XF:03IDC-ES{MC:7', name='mc7')

# questar_f = EpicsMotor('XF:03IDC-ES{MC:8-Ax:1}Mtr', name='questar_f')

mc8 = HxnTurboPmacController('XF:03IDC-ES{MC:8', name='mc8')
# mc9 = HxnTurboPmacController('XF:03IDC-ES{MC:9', name='mc9')


class HxnSlitC(MotorBundle):
    '''HXN slit device, with vertical/horizontal gaps/centers'''
    vgap = Cpt(EpicsMotor, '-Ax:Vgap}Mtr')
    vcen = Cpt(EpicsMotor, '-Ax:Vcen}Mtr')
    hgap = Cpt(EpicsMotor, '-Ax:Hgap}Mtr')
    hcen = Cpt(EpicsMotor, '-Ax:Hcen}Mtr')


s5 = HxnSlitC('XF:03IDC-ES{Slt:5', name='s5')
s6 = HxnSlitC('XF:03IDC-ES{Slt:6', name='s6')


# mc10 = HxnTurboPmacController('XF:03IDC-ES{MC:10', name='mc10')


class HxnDetectorPositioner(MotorBundle):
    '''HXN X/Y positioner device'''
    x = Cpt(EpicsMotor, '-Ax:X}Mtr')
    y = Cpt(EpicsMotor, '-Ax:Y}Mtr')
    z = Cpt(EpicsMotor, '-Ax:Z}Mtr')

class HxnDetectorPositionerNumbered(MotorBundle):
    '''HXN X/Y positioner device PVs named like -Ax:1}Mtr '''
    x = Cpt(EpicsMotor, '-Ax:1}Mtr')
    y = Cpt(EpicsMotor, '-Ax:2}Mtr')
    z = Cpt(EpicsMotor, '-Ax:3}Mtr')



fdet1 = HxnDetectorPositioner('XF:03IDC-ES{Det:Vort', name='fdet1')
fdet2 = HxnDetectorPositioner('XF:03IDC-ES{Det:Bruk', name='fdet2')

bs_x = EpicsMotor('XF:03IDC-ES{MC:12-Ax:4}Mtr', name='bs_x')
bs_y = EpicsMotor('XF:03IDC-ES{MC:12-Ax:5}Mtr', name='bs_y')

difftrans = HxnDetectorPositionerNumbered('XF:03IDC-ES{MC:14', name='difftrans')

# difftrans_x = EpicsMotor('XF:03IDC-ES{MC:14-Ax:1}Mtr', name='DiffTransX')
# difftrans_y = EpicsMotor('XF:03IDC-ES{MC:14-Ax:2}Mtr', name='DiffTransY')
# difftrans_z = EpicsMotor('XF:03IDC-ES{MC:14-Ax:3}Mtr', name='DiffTransZ')


mc12 = HxnTurboPmacController('XF:03IDC-ES{MC:12', name='mc12')


class DetectorStation(PseudoPositioner):
    # Real axis
    z = Cpt(EpicsMotor, '-Ax:Z}Mtr')
    x = Cpt(EpicsMotor, '-Ax:X}Mtr')
    y1 = Cpt(EpicsMotor, '-Ax:Y1}Mtr')
    y2 = Cpt(EpicsMotor, '-Ax:Y2}Mtr')
    yaw = Cpt(EpicsMotor, '-Ax:Yaw}Mtr')
    cx = Cpt(EpicsMotor, '-Ax:C1}Mtr')
    cy = Cpt(EpicsMotor, '-Ax:C2}Mtr')
    cz = Cpt(EpicsMotor, '-Ax:C3}Mtr')

    # pseudo axis
    gamma = Cpt(PseudoSingle)
    delta = Cpt(PseudoSingle)
    r = Cpt(PseudoSingle)

    def __init__(self, prefix, **kwargs):
        super().__init__(prefix, **kwargs)

        # The subscribe callback expects methods to exist during
        # session teardown that get removed, which causes errors
        # on exiting bsui. Solution is to bind those methods beforehand
        self._deg2rad = np.deg2rad
        self._sin = np.sin
        self._pi = np.pi
        self._nan = np.nan
        self._arctan = np.arctan
        self._cos = np.cos
        self._rad2deg = np.rad2deg

    @pseudo_position_argument
    def forward(self, position):
        gamma = self._deg2rad(position.gamma)
        delta = self._deg2rad(position.delta)
        r = position.r

        beta = self._deg2rad(89.337)

        diff_z = self.z.position

        z_yaw = 574.668 + 581.20 + diff_z
        z1 = 574.668 + 395.2 + diff_z
        z2 = z1 + 380
        d = 395.2


        # z_yaw = 574.668 + 581.20 + 7.2
        # z1 = 574.668 + 395.2 - 20 + 8
        # y_offset = -1.2
        # d = 395.2


        x_yaw = self._sin(gamma) * z_yaw / self._sin(beta + gamma)
        R_yaw = self._sin(beta) * z_yaw / self._sin(beta + gamma)
        R1 = R_yaw - (z_yaw - z1)
        R2 = R_yaw - (z_yaw - z2)
        y1 = np.tan(delta) * R1
        y2 = np.tan(delta) * R2
        R_det = R1 / np.cos(delta) - d
        dz = r - R_det
        if x_yaw > 787 or x_yaw < -200:
            raise ValueError(f'diff_x = {-x_yaw}'
                              ' out of range, move diff_z '
                              'upstream and try again')
        elif dz < -250 or dz > 0:
            raise ValueError(f'diff_cz = {dz}'
                              ' out of range, move diff_z up or down stream and try again')
        elif y1 > 750:
            raise ValueError(f'diff_y1 = {y1} out of range, move diff_z upstream '
                  'and try again')
        elif y2 > 1000:
            raise ValueError(f'diff_y2 = {y2} out of range, move diff_z upstream '
                  'and try again')

        return self.RealPosition(z=diff_z,
                                 x=-x_yaw,
                                 y1=y1,
                                 y2=y2,
                                 yaw=np.rad2deg(gamma),
                                 cx=self.cx.position,
                                 cy=self.cy.position,
                                 cz=dz)

    @real_position_argument
    def inverse(self, position):
        diff_z = position.z
        diff_yaw = self._deg2rad(position.yaw)
        diff_cz = position.cz
        diff_x = position.x
        diff_y1 = position.y1
        diff_y2 = position.y2

        gamma = diff_yaw
        beta = 89.337 * self._pi / 180
        z_yaw = 574.668 + 581.20 + diff_z
        z1 = 574.668 + 395.2 + diff_z
        z2 = z1 + 380
        d = 395.2

        x_yaw = self._sin(gamma) * z_yaw / self._sin(beta + gamma)
        R_yaw = self._sin(beta) * z_yaw / self._sin(beta + gamma)
        R1 = R_yaw - (z_yaw - z1)
        R2 = R_yaw - (z_yaw - z2)


        if abs(x_yaw + diff_x) > 3:
            gamma = delta = r = self._nan
        elif abs(diff_y1 / R1 - diff_y2 / R2) > 0.01:
            gamma = delta = r = self._nan
        else:
            delta = self._arctan(diff_y1 / R1)
            r = R1 / self._cos(delta) - d + diff_cz

        return self.PseudoPosition(gamma=self._rad2deg(gamma),
                                   delta=self._rad2deg(delta),
                                   r=r)


diff = DetectorStation('XF:03IDC-ES{Diff', name='diff')
s7 = HxnSlitC('XF:03IDC-ES{Slt:7', name='s7')


class HxnFilterBank(Device):
    """
    HXN attenuator filter bank driven by string commands.

    Command format: "I<n>" inserts slot n, "R<n>" removes slot n (n = 1..4).
    Slots are ordered thickest to thinnest, see `thicknesses`.

    Status<n> PVs read 1 when slot n is in, 0 when out.

    Example:
        al_filter.insert(400)            # same as caput(..., "I3")
        al_filter.remove(400)            # same as caput(..., "R3")
        al_filter.remove_all()
        al_filter.status()               # print IN/OUT for each slot
        al_filter.inserted()             # e.g. [1600, 400]
        al_filter.total_thickness()      # e.g. 2000
        RE(al_filter.insert_plan(400))   # inside a bluesky plan
    """
    cmd = Cpt(EpicsSignal, 'sendCommand.VAL', string=True, kind='omitted')
    status1 = Cpt(EpicsSignalRO, 'Status1', kind='config')
    status2 = Cpt(EpicsSignalRO, 'Status2', kind='config')
    status3 = Cpt(EpicsSignalRO, 'Status3', kind='config')
    status4 = Cpt(EpicsSignalRO, 'Status4', kind='config')

    def __init__(self, prefix, thicknesses, **kwargs):
        super().__init__(prefix, **kwargs)
        self.thicknesses = list(thicknesses)

    def _slot(self, thickness):
        """
        Convert a thickness (um) to its slot number (1..4).

        Args:
            thickness: filter thickness in um, must be in self.thicknesses

        Returns:
            int slot number
        """
        if thickness not in self.thicknesses:
            raise ValueError(f"[FILTER] {self.name}: {thickness} um not available, "
                             f"choose from {self.thicknesses}")
        return self.thicknesses.index(thickness) + 1

    def _status_signals(self):
        return [self.status1, self.status2, self.status3, self.status4]

    def is_in(self, thickness):
        """
        Check whether a filter is inserted.

        Args:
            thickness: filter thickness in um

        Returns:
            True if the Status PV reads 1, else False
        """
        sig = self._status_signals()[self._slot(thickness) - 1]
        return int(sig.get()) == 1

    def inserted(self):
        """
        Returns:
            list of thicknesses (um) currently inserted
        """
        return [t for t, sig in zip(self.thicknesses, self._status_signals())
                if int(sig.get()) == 1]

    def total_thickness(self):
        """
        Returns:
            sum of inserted thicknesses in um
        """
        return sum(self.inserted())

    def status(self):
        """
        Print IN/OUT for every slot and the total inserted thickness.

        Returns:
            dict {thickness_um: True/False}
        """
        state = {t: int(sig.get()) == 1
                 for t, sig in zip(self.thicknesses, self._status_signals())}
        print(f"[FILTER] {self.name} status:")
        for slot, (t, is_in) in enumerate(state.items(), start=1):
            print(f"    slot {slot}: {t:>5} um  {'IN' if is_in else 'OUT'}")
        print(f"    total inserted: {sum(t for t, v in state.items() if v)} um")
        return state

    def insert(self, thickness):
        self.cmd.put(f"I{self._slot(thickness)}")
        print(f"[FILTER] {self.name}: inserted {thickness} um")

    def remove(self, thickness):
        self.cmd.put(f"R{self._slot(thickness)}")
        print(f"[FILTER] {self.name}: removed {thickness} um")

    def remove_all(self, wait=0.5):
        for t in self.thicknesses:
            self.remove(t)
            time.sleep(wait)

    def insert_plan(self, thickness, wait=0.5):
        slot = self._slot(thickness)
        yield from bps.abs_set(self.cmd, f"I{slot}", wait=True)
        yield from bps.sleep(wait)
        if int(self._status_signals()[slot - 1].get()) != 1:
            raise RuntimeError(
                f"[FILTER] {self.name}: insertion of {thickness} um not confirmed")

    def remove_plan(self, thickness, wait=0.5):
        slot = self._slot(thickness)
        yield from bps.abs_set(self.cmd, f"R{slot}", wait=True)
        yield from bps.sleep(wait)
        if int(self._status_signals()[slot - 1].get()) != 0:
            raise RuntimeError(
                f"[FILTER] {self.name}: removal of {thickness} um not confirmed")


al_filter = HxnFilterBank('XF:03IDC-ES{Flt:1}', thicknesses=[1600, 800, 400, 200], name='al_filter')
si_filter = HxnFilterBank('XF:03IDC-ES{Flt:2}', thicknesses=[1200, 600, 300, 110], name='si_filter')


class HxnFoilWheel(Device):
    """
    Energy calibration foil wheel. The motor position (close to an integer)
    selects which slot is in the beam. Same motor as s3.outb.

    Example:
        foil_wheel.status()            # print current foil
        foil_wheel.current()           # e.g. (4, 'Fe')
        foil_wheel.insert('Cu')        # by element
        foil_wheel.insert(1)           # by slot number (open)
        RE(foil_wheel.insert_plan('Fe'))
    """
    motor = Cpt(EpicsMotor, '')

    # slot number : (element, description) as labeled on the wheel
    foils = {
        1: ('open', 'open'),
        2: ('Cr', 'Cr 2um on Al'),
        3: ('Mn', 'Mn ~400 mesh'),
        4: ('Fe', 'Fe 7.5um'),
        5: ('Ni', 'Ni 6um'),
        6: ('Pt', 'Pt 7.5um'),
        7: ('Au', 'Au 5um'),
        8: ('user1', 'user1'),
        9: ('user2', 'user2'),
    }

    def __init__(self, prefix, tolerance=0.1, **kwargs):
        super().__init__(prefix, **kwargs)
        self.tolerance = tolerance

    def _slot(self, foil):
        """
        Args:
            foil: slot number (1..9) or element name, e.g. 'Fe', 'open'

        Returns:
            int slot number
        """
        if isinstance(foil, (int, np.integer)) and foil in self.foils:
            return int(foil)
        for slot, (element, _) in self.foils.items():
            if str(foil).lower() == element.lower():
                return slot
        options = ", ".join(f"{s}:{e}" for s, (e, _) in self.foils.items())
        raise ValueError(f"[FOIL] unknown foil {foil!r}, choose from {options}")

    def current(self):
        """
        Returns:
            (slot, element) for the foil in the beam, or (None, None) if the
            wheel is between slots.
        """
        pos = self.motor.position
        slot = int(round(pos))
        if abs(pos - slot) > self.tolerance or slot not in self.foils:
            return None, None
        return slot, self.foils[slot][0]

    def status(self):
        pos = self.motor.position
        slot, _ = self.current()
        if slot is None:
            print(f"[FOIL] {self.name}: at {pos:.3f}, between slots")
        else:
            print(f"[FOIL] {self.name}: slot {slot} - {self.foils[slot][1]} (RBV {pos:.3f})")
        return slot

    def insert(self, foil):
        slot = self._slot(foil)
        self.motor.move(slot, wait=True)
        self.status()

    def insert_plan(self, foil):
        slot = self._slot(foil)
        yield from bps.mv(self.motor, slot)


foil_wheel = HxnFoilWheel('XF:03IDC-OP{Slt:3-Ax:Outb}Mtr', name='foil_wheel')


class IoLogicChannel(Device):
    """
    One ioLogic digital output channel: write 1/0 to DO:<n>-Cmd,
    read back 1/0 from DO:<n>-Sts.

    Example:
        iologic.do2.set_state(1)           # switch on and confirm readback
        iologic.do2.get_state()            # 1 or 0
    """
    cmd = Cpt(EpicsSignal, 'Cmd', kind='omitted')
    sts = Cpt(EpicsSignalRO, 'Sts', kind='config')

    def get_state(self):
        return int(self.sts.get())

    def set_state(self, value, timeout=5.0, poll=0.1):
        """
        Write the channel and wait until the readback matches.

        Args:
            value: 1 (on / in) or 0 (off / out)
            timeout: seconds before giving up
            poll: seconds between readback checks

        Raises:
            TimeoutError if the readback does not match in time
        """
        self.cmd.put(int(value))
        t0 = time.monotonic()
        while self.get_state() != int(value):
            if time.monotonic() - t0 > timeout:
                raise TimeoutError(f"[IOLOGIC] {self.name}: {self.sts.pvname} did not "
                                   f"reach {int(value)} within {timeout} s")
            time.sleep(poll)


class HxnIoLogic(Device):
    """
    Moxa ioLogic E1214 (10.66.18.86). Each DO channel drives a different
    device, see `labels`. Use the device-specific objects (e.g. eiger_filters)
    instead of switching channels directly where possible.

    Example:
        iologic.status()
        iologic.do4.set_state(1)       # He backfill valve open
    """
    do1 = Cpt(IoLogicChannel, 'DO:1-')
    do2 = Cpt(IoLogicChannel, 'DO:2-')
    do3 = Cpt(IoLogicChannel, 'DO:3-')
    do4 = Cpt(IoLogicChannel, 'DO:4-')
    do5 = Cpt(IoLogicChannel, 'DO:5-')
    do6 = Cpt(IoLogicChannel, 'DO:6-')

    labels = {
        'do1': 'Merlin attenuator',
        'do2': 'Eiger attenuator A',
        'do3': 'Eiger attenuator B',
        'do4': 'He backfill valve',
        'do5': 'Eiger attenuator C',
        'do6': 'unused',
    }

    def status(self):
        print(f"[IOLOGIC] {self.name} status:")
        for attr, label in self.labels.items():
            print(f"    {attr}: {label:<20} {getattr(self, attr).get_state()}")


class HxnEigerFilters(Device):
    """
    Eiger attenuators A, B, C on the ioLogic (DO:2, DO:3, DO:5).
    1 = inserted, 0 = removed. Only these three channels are touched.

    Example:
        eiger_filters.status()
        eiger_filters.insert('a')
        eiger_filters.insert('a', 'c')
        eiger_filters.remove_all()
    """
    a = Cpt(IoLogicChannel, 'DO:2-')
    b = Cpt(IoLogicChannel, 'DO:3-')
    c = Cpt(IoLogicChannel, 'DO:5-')

    filter_names = ('a', 'b', 'c')

    def _channels(self, names):
        """
        Args:
            names: filter names, e.g. ('a', 'c')

        Returns:
            list of IoLogicChannel
        """
        chans = []
        for n in names:
            key = str(n).lower()
            if key not in self.filter_names:
                raise ValueError(f"[EIGER FILTER] unknown filter {n!r}, "
                                 f"choose from {self.filter_names}")
            chans.append(getattr(self, key))
        return chans

    def inserted(self):
        return [n for n in self.filter_names if getattr(self, n).get_state() == 1]

    def status(self):
        state = {n: getattr(self, n).get_state() == 1 for n in self.filter_names}
        print(f"[EIGER FILTER] {self.name} status:")
        for n, is_in in state.items():
            print(f"    {n.upper()}: {'IN' if is_in else 'OUT'}")
        return state

    def insert(self, *names, timeout=5.0):
        for ch in self._channels(names):
            ch.set_state(1, timeout=timeout)
        print(f"[EIGER FILTER] {self.name}: inserted {', '.join(n.upper() for n in names)}")

    def remove(self, *names, timeout=5.0):
        for ch in self._channels(names):
            ch.set_state(0, timeout=timeout)
        print(f"[EIGER FILTER] {self.name}: removed {', '.join(n.upper() for n in names)}")

    def remove_all(self, timeout=5.0):
        self.remove(*self.filter_names, timeout=timeout)


iologic = HxnIoLogic('XF:03IDC-ES{IO:1}', name='iologic')
eiger_filters = HxnEigerFilters('XF:03IDC-ES{IO:1}', name='eiger_filters')


class ApcOutlet(Device):
    """
    One outlet of an APC switched rack PDU: <prefix>-Sel reads and writes 'On' / 'Off'.

    Example:
        anc350_pdu.outlet4.is_on()       # True / False
        anc350_pdu.outlet4.off()         # switch off and confirm the readback
    """
    sel = Cpt(EpicsSignal, '-Sel', string=True, kind='omitted')

    def is_on(self):
        return self.sel.get() == 'On'

    def _switch(self, state, timeout=10.0, poll=0.2):
        self.sel.put(state)
        t0 = time.monotonic()
        while self.sel.get() != state:
            if time.monotonic() - t0 > timeout:
                raise TimeoutError(f"[PDU] {self.name}: {self.sel.pvname} did not "
                                   f"read {state} within {timeout} s")
            time.sleep(poll)

    def on(self, timeout=10.0):
        self._switch('On', timeout)

    def off(self, timeout=10.0):
        self._switch('Off', timeout)


class HxnAnc350Pdu(Device):
    """
    APC switched rack PDU 'PDU1 ANC350s': powers the ANC350 controllers of the MLL / ZP stages.
    Outlet n powers ANC350-n, except outlet 2 (Vortex IOC); ANC350-2 is not on this PDU.

    Example:
        anc350_pdu.status()
        anc350_pdu.outlet6.off()         # ANC350-6 off (its motors cannot move)
        anc350_pdu.outlet6.on()
    """
    outlet1 = Cpt(ApcOutlet, '1')
    outlet2 = Cpt(ApcOutlet, '2')
    outlet3 = Cpt(ApcOutlet, '3')
    outlet4 = Cpt(ApcOutlet, '4')
    outlet5 = Cpt(ApcOutlet, '5')
    outlet6 = Cpt(ApcOutlet, '6')
    outlet7 = Cpt(ApcOutlet, '7')
    outlet8 = Cpt(ApcOutlet, '8')

    labels = {1: 'ANC350-1', 2: 'Vortex IOC', 3: 'ANC350-3', 4: 'ANC350-4',
              5: 'ANC350-5', 6: 'ANC350-6', 7: 'ANC350-7', 8: 'ANC350-8'}

    def status(self):
        for n, label in self.labels.items():
            print(f"outlet {n}  {label:<11} {getattr(self, f'outlet{n}').sel.get()}")


class HxnIocControl(Device):
    """
    devIocStats controls of one IOC (PVs <prefix>:SysReset, <prefix>:HEARTBEAT).
    reboot() writes SysReset = 1: the IOC restarts, so its PVs disconnect for a while
    ('Virtual circuit disconnect' warnings are expected). is_running() reads the HEARTBEAT.

    Example:
        anc350_iocs.ioc4.reboot()
        anc350_iocs.ioc4.is_running()    # True once the IOC answers again
    """
    sys_reset = Cpt(EpicsSignal, ':SysReset', kind='omitted')
    heartbeat = Cpt(EpicsSignalRO, ':HEARTBEAT', kind='omitted')

    def is_running(self, timeout=5.0, verbose=False):
        """
        True if the IOC answers: its HEARTBEAT can be read within timeout seconds.

        Args:
            timeout: seconds to wait for the PV to connect and answer.
            verbose: print the reason when the IOC does not answer.
        Returns:
            True / False
        """
        try:
            self.heartbeat.wait_for_connection(timeout=timeout)
            return self.heartbeat.get(timeout=timeout, use_monitor=False) is not None
        except Exception as ex:  # not connected, timeout, IOC restarting
            if verbose:
                print(f"[IOC] {self.name}: no answer from {self.heartbeat.pvname} ({ex!r})")
            return False

    def reboot(self, timeout=5.0):
        """
        Restart the IOC by writing SysReset = 1.

        Args:
            timeout: seconds to wait for the SysReset PV to connect.
        Example:
            anc350_iocs.ioc4.reboot()
        """
        try:
            self.sys_reset.wait_for_connection(timeout=timeout)
            self.sys_reset.put(1, use_complete=False)
        except Exception as ex:
            print(f"[IOC] {self.name}: reboot FAILED, could not write {self.sys_reset.pvname} ({ex!r})")
            return
        print(f"[IOC] {self.name}: reboot requested ({self.sys_reset.pvname})")


class HxnAnc350Iocs(Device):
    """
    IOCs of the ANC350 controllers (anc350-1 .. anc350-8 on xf03id1-inst-ioc1).

    Example:
        anc350_iocs.status()
        anc350_iocs.ioc6.reboot()
    """
    ioc1 = Cpt(HxnIocControl, 'anc350-1}')
    ioc2 = Cpt(HxnIocControl, 'anc350-2}')
    ioc3 = Cpt(HxnIocControl, 'anc350-3}')
    ioc4 = Cpt(HxnIocControl, 'anc350-4}')
    ioc5 = Cpt(HxnIocControl, 'anc350-5}')
    ioc6 = Cpt(HxnIocControl, 'anc350-6}')
    ioc7 = Cpt(HxnIocControl, 'anc350-7}')
    ioc8 = Cpt(HxnIocControl, 'anc350-8}')

    def status(self):
        for n in range(1, 9):
            ioc = getattr(self, f'ioc{n}')
            print(f"anc350-{n}  {'running' if ioc.is_running(verbose=True) else 'NOT responding'}")


anc350_pdu = HxnAnc350Pdu('XF:03IDC-ES{PDU:1}Sw:', name='anc350_pdu')
anc350_iocs = HxnAnc350Iocs('XF:03IDC-ES{IOC:', name='anc350_iocs')
