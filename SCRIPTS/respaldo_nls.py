"""Consulta y respalda IOS por SSH. Solo lectura; salida real creada al ejecutar."""
import argparse, getpass, json, time
from pathlib import Path
import paramiko

def until_prompt(channel, seconds=30):
    deadline=time.monotonic()+seconds
    result=''
    while time.monotonic()<deadline:
        if channel.recv_ready():
            chunk=channel.recv(65535).decode('utf-8','replace')
            if not chunk: raise RuntimeError('Sesion cerrada')
            result+=chunk
            tail=result.rstrip().splitlines()[-1] if result.rstrip() else ''
            if tail.endswith(('#','>')): return result
            if tail.lower().endswith('password:'): return result
        else: time.sleep(.1)
    raise TimeoutError('No llego el prompt; no se considera respaldo exitoso')

def command(ch, cmd):
    ch.send(cmd+'\n')
    result=until_prompt(ch)
    if '% Invalid' in result or '% Error' in result or '% Authorization failed' in result:
        raise RuntimeError(result)
    return result

def main():
    ap=argparse.ArgumentParser()
    ap.add_argument('--inventory',default='inventario.json')
    ap.add_argument('--known-hosts',required=True,help='Claves SSH verificadas previamente')
    ap.add_argument('--output',default='respaldos')
    ap.add_argument('--user',default='adminlocal')
    args=ap.parse_args()
    devices=json.loads(Path(args.inventory).read_text(encoding='utf-8-sig'))
    password=getpass.getpass('Contrasena SSH: ')
    enable_secret=getpass.getpass('Clave enable si aplica (Enter si no tiene): ')
    out=Path(args.output)/time.strftime('%Y%m%d-%H%M%S');out.mkdir(parents=True)
    results=[]
    for dev in devices:
        client=paramiko.SSHClient();client.load_host_keys(args.known_hosts)
        client.set_missing_host_key_policy(paramiko.RejectPolicy())
        try:
            client.connect(dev['host'],username=args.user,password=password,timeout=10,
                           auth_timeout=15,banner_timeout=15,allow_agent=False,look_for_keys=False)
            ch=client.invoke_shell(width=200,height=1000);prompt=until_prompt(ch)
            if prompt.rstrip().endswith('>'):
                ch.send('enable\n');prompt=until_prompt(ch)
                if prompt.rstrip().lower().endswith('password:'):
                    ch.send(enable_secret+'\n');prompt=until_prompt(ch)
                if not prompt.rstrip().endswith('#'):raise RuntimeError('Sin modo privilegiado')
            command(ch,'terminal length 0')
            run=command(ch,'show running-config')
            if 'hostname ' not in run or 'end' not in run:raise RuntimeError('Salida incompleta')
            (out/(dev['name']+'.cfg')).write_text(run,encoding='utf-8')
            state=command(ch,'show ip interface brief')
            (out/(dev['name']+'-interfaces.txt')).write_text(state,encoding='utf-8')
            results.append(dict(device=dev['name'],status='OK'))
            print(dev['name']+': respaldo recibido')
        except Exception as exc:
            results.append(dict(device=dev['name'],status='ERROR',error=str(exc)))
            print(dev['name']+': ERROR: '+str(exc))
        finally:client.close()
    (out/'resultado.json').write_text(json.dumps(results,indent=2),encoding='utf-8')
    raise SystemExit(1 if any(x['status']=='ERROR' for x in results) else 0)
if __name__=='__main__':main()
