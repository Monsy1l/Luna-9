import math,csv,time
from route import clamp,require

from dynamics import rhs

# Adapted from python/src/telemetry.py, 6bc857f. Total engine force along parallel nozzles.
def projections(engine,thruster,vessel):
    direction = thruster.thrust_direction(vessel.surface_reference_frame)
    thrust=engine.thrust
    thrust_up = thrust * direction[0]
    thrust_east = thrust * direction[2]
    return thrust_up,thrust_east

HEADER='time_s,height_m,v_vertical_m_s,v_horizontal_m_s,mass_kg'.split(',')

def control(h,vz,n,e,g,maxacc):
    target=math.sqrt(1.45**2+7*max(0,h-6))
    brake=3.5 if h>6 else 0
    az=clamp(g+brake+1.4*(-target-vz),.3,.59*maxacc)
    an=clamp(-n*.47,-1.7,1.7)
    ae=clamp(-e*.47,-1.7,1.7)
    return ((az,an,ae) if h>10 else (1,0,0)),clamp(math.hypot(az,an,ae)/maxacc,0,1)

def land(job):
    sc=job.sc
    meta=job.meta
    threshold=meta['threshold']
    v=sc.active_vessel
    b=v.orbit.body
    a=v.auto_pilot
    k=v.control
    body=b.reference_frame
    surface=v.surface_reference_frame
    f=v.flight(body)
    require(b.name=='Mun' and v.name.startswith('Luna9') and k.current_stage==1 and
            f.bedrock_altitude>threshold+350 and f.vertical_speed<-100 and k.throttle==0,'bad descent state')
    mu=b.gravitational_parameter
    radius=b.equatorial_radius
    engines=v.parts.engines
    require(len(engines)==1 and len(engines[0].thrusters)>0,'expected one landing engine')
    engine=engines[0]
    thruster=engine.thrusters[0]
    axes=[t.thrust_direction(v.reference_frame) for t in engine.thrusters] if len(engine.thrusters)>1 else []
    require(all(math.dist(axis,axes[0])<0.001 for axis in axes),'nonparallel nozzles')
    meta['nozzles']=len(engine.thrusters)
    omega=b.rotational_speed
    isp=engine.vacuum_specific_impulse
    fuel=sum(v.resources.amount(name)*v.resources.density(name) for name in ('LiquidFuel','Oxidizer'))
    meta.update(R=radius,mu=mu,Omega=omega,Isp=isp,m_min=v.mass-fuel,fuel_assumption='all remaining LF/Ox accessible')
    sc.altimeter_mode=sc.AltimeterMode.agl
    a.reference_frame=surface
    a.target_direction=(1,0,0)
    a.engaged=True
    k.gear=True
    meta.update(armed_ut=sc.ut,h_armed=f.bedrock_altitude,parts_begin=len(v.parts.all),gear=k.gear,
                gimbal=v.parts.engines[0].gimbal_locked,site_start=[f.latitude,f.longitude])
    job.phase('armed')
    job.shot('ready')
    t0=None
    last=-1
    frame=0
    started=sc.ut
    with (job.folder/'ksp.csv').open('x',encoding='utf8',newline='') as outcsv, (job.folder/'control.csv').open('x',encoding='utf8',newline='') as control_file:
        cwriter=csv.writer(control_file)
        cwriter.writerow(['time_s','thrust_up_N','thrust_east_N'])
        wr=csv.writer(outcsv)
        wr.writerow(HEADER)
        while True:
            ut=sc.ut
            if t0 is not None and ut-t0<=last:time.sleep(.005);continue
            h=f.bedrock_altitude
            vz,n,e=sc.transform_direction(v.velocity(body),body,surface)
            vh=math.hypot(n,e)
            m=v.mass
            if t0 is None:
                require(ut-started<45 and h>0,'failed to reach threshold')
                if h>threshold:
                    time.sleep(.016)
                    continue
                if 'command_ut' not in meta:
                    meta.update(command_ut=ut,command_height=h)
                    r=radius+f.mean_altitude
                    g=-rhs((r,0,vz,e+omega*r,m),mu,isp,0,0)[2]
                    direction,power=control(h,vz,n,e,g,v.available_thrust/m)
                    a.target_direction=direction
                    k.throttle=power
                    continue
                require(ut-meta['command_ut']<2,'no measured thrust')
                if engine.thrust<=0:continue
                t0=ut
                meta.update(w0=e,north0=n,z=f.mean_altitude-h)
                meta.update(start_ut=t0,angle=a.error,asl=f.mean_altitude,terrain=b.surface_height(f.latitude,f.longitude),speed=f.speed)
            t=ut-t0
            last=t
            meta['last']=t
            up,east=projections(engine,thruster,v)
            cwriter.writerow([t,up,east])
            control_file.flush()
            meta['t_limit']=t
            wr.writerow([t,h,vz,vh,m])
            outcsv.flush()
            if v.situation.name=='landed':
                k.throttle=0
                meta.update(contact=t,h_contact=h,ell=h,ell_source='first LANDED poll')
                job.shot('contact')
                job.phase('contact')
                break
            require(t<=110 and h>=0 and v.name.startswith('Luna9') and sc.active_vessel==v,'flight interrupted')
            r=radius+f.mean_altitude
            # Radial force needed to cancel gravity less centrifugal acceleration.
            g=-rhs((r,0,vz,e+omega*r,m),mu,isp,0,0)[2]
            maxacc=v.available_thrust/m
            require(maxacc>0,'no thrust available')
            direction,power=control(h,vz,n,e,g,maxacc)
            a.target_direction=direction
            k.throttle=power
            if t>=frame:
                if frame==0:job.shot('start')
                if frame==10:job.shot('brake')
                if frame==25:job.shot('approach')
                frame+=5
                job.status(b.name,ut,k.current_stage,f.mean_altitude,vz,vh,m)
                job.log()
            time.sleep(.014)
    k.throttle=0
    a.engaged=False
    time.sleep(4)
    job.shot('end')
    meta.update(final=v.situation.name,coords_end=[f.latitude,f.longitude],height_end=f.bedrock_altitude,parts=len(v.parts.all))
    job.log()
    require(meta['final']=='landed','not settled after contact')
    job.save('landed')
    job.phase('landed')
    time.sleep(.5)


