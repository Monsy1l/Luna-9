"""Flight operations for KSP 1.12.5 only. All references are provided by the live driver."""
from math import *
import time,csv

def require(test,reason):
    if not test:raise RuntimeError(reason)
def clamp(x,l,h):return max(l,min(h,x))
def dot(x,y):return sum(i*j for i,j in zip(x,y))
def unit(x):return tuple(i/hypot(*x) for i in x)
def local(v,b):
    return sc.transform_direction(v.velocity(b.reference_frame),b.reference_frame,v.surface_reference_frame)
def point(p,h=90):
    a.reference_frame=v.surface_reference_frame
    a.target_pitch_and_heading(p,h)
    a.engaged=True
def cut():
    k.throttle=0
    a.engaged=False
def bind(job):
    global sc,v,b,o,k,a,f,sf,shot,save,ctx
    ctx=job
    sc=job.sc
    v=sc.active_vessel
    require(v.name.startswith('Luna9'),'unexpected vessel')
    b=v.orbit.body
    o=v.orbit
    k=v.control
    a=v.auto_pilot
    f=v.flight(b.reference_frame)
    sf=v.flight()
    shot=job.shot
    save=job.save
def info():
    ctx.status(b.name,sc.ut,k.current_stage,f.mean_altitude,f.vertical_speed,f.horizontal_speed,v.mass)

def ascent():
    require(b.name=='Kerbin' and k.current_stage==7 and 124000<v.mass<126000 and v.situation.name=='pre_launch','not LabPad01')
    shot('pad')
    info()
    point(90)
    k.throttle=1
    time.sleep(.4)
    k.activate_next_stage()
    last=0
    stage=k.current_stage
    require(stage==6,'no liftoff')
    eng={i:[e for e in v.parts.engines if e.part.decouple_stage==i] for i in range(2,6)}
    start=sc.ut
    try:
        while True:
            t=sc.ut
            require(t-start<250,'ascent time limit')
            alt=f.mean_altitude
            sp=f.speed
            ap=o.apoapsis_altitude
            if ap>=94000 or (sp>2200 and alt>70000): break
            if stage>=3 and all(not e.has_fuel for e in eng[stage-1]):
                k.activate_next_stage()
                if stage==3:k.activate_next_stage()
                stage=k.current_stage
                shot('stage'+str(stage))
            target=clamp(94-sp*.087,42,90) if sp<600 else max(0,42-(sp-600)*.041)
            if alt>17000:target=clamp(target+(48-o.time_to_apoapsis)*.45,-3,42)
            if alt>40000:target=clamp((40-o.time_to_apoapsis)*.55,-4,18)
            a.target_pitch_and_heading(target,90)
            if t-last>5:info();last=t
            require(f.vertical_speed>=-25,'falling during launch')
            if ap>88000:k.throttle=clamp((94000-ap)/6000,.13,1)
            time.sleep(.08)
    finally:cut()
    for ant in v.parts.antennas:
        if ant.deployable:ant.deployed=True
    save('coast')
    shot('coast')
    if o.time_to_apoapsis>85:sc.warp_to(sc.ut+o.time_to_apoapsis-75,50,2)
    point(0)
    start=sc.ut
    try:
        while o.periapsis_altitude<80000:
            require(sc.ut-start<170,'circularization time limit')
            if k.current_stage==3 and v.available_thrust<1:
                k.activate_next_stage()
                k.activate_next_stage()
            dv=sqrt(b.gravitational_parameter/(b.equatorial_radius+f.mean_altitude))-v.flight(b.non_rotating_reference_frame).horizontal_speed
            if dv<0:break
            eta=o.time_to_apoapsis
            a.target_pitch_and_heading(clamp(-f.vertical_speed*.43,-18,18),90)
            if eta<dv/(max(1,v.available_thrust/v.mass))*.52+1 or f.vertical_speed<1:
                k.throttle=clamp(dv/max(1,v.available_thrust/v.mass),.04,1)
            if sc.ut-last>3:info();last=sc.ut
            time.sleep(.06)
    finally:cut()
    require(o.periapsis_altitude>70000 and o.eccentricity<1,'no stable Kerbin orbit')
    save('orbit')
    shot('orbit')

def transfer():
    ref=b.non_rotating_reference_frame
    mun=sc.bodies['Mun']
    mu=b.gravitational_parameter
    ut=sc.ut+260
    rm=mun.orbit.semi_major_axis
    ra=13.4e6
    for _ in range(7):
        x=o.position_at(ut,ref)
        r=hypot(*x)
        sma=(r+ra)/2
        e=1-r/sma
        E=acos((1-rm/sma)/e)
        t=(E-e*sin(E))*sqrt(sma**3/mu)
        angle=acos((sma*(1-e*e)/rm-1)/e)
        m=mun.orbit.position_at(ut+t,ref)
        y=o.position_at(ut+1,ref)
        ahead=tuple(j-i for i,j in zip(x,y))
        err=(atan2(dot(unit(ahead),m),dot(unit(x),m))-angle+pi)%(2*pi)-pi
        ut+=err/(o.speed_at(ut)/r-2*pi/mun.orbit.period)
        if ut<sc.ut+210:ut+=o.period
    dv=sqrt(mu*(2/r-1/sma))-o.speed_at(ut)
    n=k.add_node(ut,prograde=dv)
    time.sleep(.4)
    best=None
    for off in [20,18,22,16,24,14,26,12,28,10,30,8,32,6,34,4,36,2,38,0,40,-18,-20,-22,-24,-26,-28]:
        n.ut=ut+off
        time.sleep(.18)
        q=n.orbit.next_orbit
        if q and q.body.name=='Mun':
            pe=q.periapsis_altitude
            if 14000<pe<50000 and (best is None or abs(pe-22000)<best[0]):best=(abs(pe-22000),off)
            if best and best[0]<6500:break
    require(best is not None,'no suitable Mun encounter')
    n.ut=ut+best[1]
    time.sleep(.4)
    d=unit(n.burn_vector(ref))
    dv=n.delta_v
    require(790<dv<950 and n.time_to>100 and n.orbit.next_orbit.body.name=='Mun','invalid transfer')
    dt=dv/(v.available_thrust/v.mass)*.9
    sc.warp_to(n.ut-max(85,dt*.6+25),50)
    a.reference_frame=ref
    a.target_direction=d
    a.engaged=True
    try:
        while n.time_to>dt*.51:time.sleep(.12)
        require(a.error<4 and n.time_to>0,'missed maneuver')
        while True:
            rem=dot(n.remaining_burn_vector(ref),d)
            if rem<.25:break
            require(n.time_to>-100 and a.error<10,'transfer interrupted')
            if k.current_stage==3 and v.available_thrust<1:
                k.throttle=0
                k.activate_next_stage()
                k.activate_next_stage()
                time.sleep(.3)
                a.target_direction=d
                a.engaged=True
            k.throttle=clamp(rem/(max(v.available_thrust/v.mass,1)*.52),.005,1)
            time.sleep(.03)
    finally:cut()
    time.sleep(.3)
    n.remove()
    time.sleep(.5)
    info()
    save('TMI')
    shot('injection')
    q=v.orbit.next_orbit
    require(q and q.body.name=='Mun' and 8000<q.periapsis_altitude<65000,'trajectory outside capture range')
    if o.time_to_soi_change>100:sc.warp_to(sc.ut+o.time_to_soi_change-60,1000)
    if v.orbit.body.name=='Kerbin':sc.warp_to(sc.ut+v.orbit.time_to_soi_change+60,10)
    time.sleep(.8)
    bind(ctx)
    require(b.name=='Mun','no entry into Mun sphere')
    shot('Mun-SOI')
    save('MunSOI')
    if o.time_to_periapsis>400:sc.warp_to(sc.ut+o.time_to_periapsis-320,100)
    shot('Mun-approach')
    save('MunApproach')

def capture_orbit():
    require(b.name=='Mun' and o.time_to_periapsis>80,'insufficient time to brake')
    if k.current_stage==3:
        k.throttle=0
        k.activate_next_stage()
        time.sleep(1)
        k.activate_next_stage()
        time.sleep(.6)
    require(k.current_stage==1 and v.available_thrust>0,'lander not available')
    per=sc.ut+o.time_to_periapsis
    if per-sc.ut>100:sc.warp_to(per-92,50)
    v.parts.engines[0].gimbal_locked=True
    ref=b.non_rotating_reference_frame
    vf=v.flight(ref)
    a.reference_frame=ref
    a.target_direction=tuple(-i for i in v.velocity(ref))
    a.engaged=True
    try:
        dv=o.speed_at(per)-sqrt(b.gravitational_parameter/o.periapsis)
        while per-sc.ut>dv/(.56*v.available_thrust/v.mass):
            a.target_direction=tuple(-i for i in v.velocity(ref))
            time.sleep(.15)
        shot('capture')
        start=sc.ut
        while sc.ut-start<145:
            rem=vf.horizontal_speed-sqrt(b.gravitational_parameter/(b.equatorial_radius+f.mean_altitude))
            if rem<.6:break
            a.target_direction=tuple(-i for i in v.velocity(ref))
            k.throttle=0 if a.error>4 else clamp(rem/(v.available_thrust/v.mass*.65),.015,.28)
            time.sleep(.045)
    finally:cut()
    time.sleep(.4)
    info()
    require(o.periapsis_altitude>8000 and o.eccentricity<1 and o.apoapsis_altitude<85000,'no safe Mun orbit')
    save('MunOrbit')
    shot('Mun-orbit')

def choose_site():
    ref=b.non_rotating_reference_frame
    sun=unit(sc.bodies['Sun'].position(ref))
    home=unit(sc.bodies['Kerbin'].position(ref))
    now=sc.ut
    options=[]
    for dt in range(140,round(o.period)+145,35):
        x=o.position_at(now+dt,ref)
        light=dot(unit(x),sun)
        signal=dot(unit(x),home)
        if light<.28 or signal<.45:continue
        lat=b.latitude_at_position(x,ref)
        lon=(b.longitude_at_position(x,ref)-degrees(b.rotational_speed)*dt+180)%360-180
        z=b.surface_height(lat,lon)
        dz=max(abs(b.surface_height(lat+u,lon+w)-z) for u,w in ((.1,0),(-.1,0),(0,.1),(0,-.1)))
        if 16000<hypot(*x)-b.equatorial_radius-z<55000:
            options.append((dz-15*light-5*signal,now+dt))
    require(options,'no suitable sunlit site')
    return min(options)[1]

def descent():
    goal=choose_site()
    if goal-sc.ut>90:sc.warp_to(goal-80,50)
    info()
    save('deorbit')
    def reverse():
        up,n,e=local(v,b)
        a.target_direction=(0,-n,-e)
    a.reference_frame=v.surface_reference_frame
    reverse()
    a.engaged=True
    try:
        while sc.ut<goal-12:
            reverse()
            time.sleep(.2)
        require(a.error<4,'bad deorbit alignment')
        shot('deorbit')
        start=sc.ut
        while sc.ut-start<38:
            vh=f.horizontal_speed
            if vh<.45:break
            if vh>15:reverse()
            require(a.error<6,'attitude lost')
            k.throttle=clamp(vh/(v.available_thrust/v.mass*.65),.006,1)
            time.sleep(.045)
    finally:cut()
    info()
    save('descent')
    shot('descent')
    k.gear=True
    require(f.horizontal_speed<8,'horizontal drift')
    h=f.bedrock_altitude
    vz=f.vertical_speed
    dt=(vz+sqrt(vz**2+2*1.41*(h-6000)))/1.41
    if dt>80:sc.warp_to(sc.ut+dt-62,10)
    point(90)
    while f.bedrock_altitude>5600:time.sleep(.05)
    k.throttle=0
    save('brake')
    shot('brake-ready')
    info()

def fly(job):
    bind(job)
    for fn in (ascent,transfer,capture_orbit,descent):
        ctx.phase(fn.__name__)
        fn()
