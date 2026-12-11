"""«Si usas este…»: la mano coge el frasco original (Kling v3 en Apimart, 5 s, 9:16). Solo planos A (frascos de marca, IA);
los frascos de Intenso nunca se animan.
Uso: AK=<clave> python3 vids.py <carpeta img> <carpeta vid> [A1 A2 …]"""
import os, sys, concurrent.futures as cf
H = os.path.dirname(os.path.abspath(__file__)); sys.path[:0] = [os.path.join(H, '..'), os.path.join(H, '..', 'ad1')]
import am, vids1

PR = ("The hand reaches in smoothly and gently grasps the perfume bottle, then lifts it a few centimetres off the table toward the camera, "
      "in natural real-time motion. Static camera, the warm daylight stays the same. The bottle keeps its exact shape, cap, colours and "
      "printed label; nothing else changes.")

if __name__ == '__main__':
    imgd, out = sys.argv[1], sys.argv[2]; ids = sys.argv[3:] or ['A1', 'A2', 'A3', 'A4']
    os.makedirs(out, exist_ok=True); b0 = am.balance()

    def one(i):
        f = os.path.join(out, i + '.mp4')
        if os.path.exists(f): return i, 'ya estaba'
        try: return i, vids1.wait(vids1.submit(os.path.join(imgd, i + '.png'), PR), f)
        except Exception as e: return i, 'ERROR ' + str(e)[:300]
    with cf.ThreadPoolExecutor(4) as ex:
        for r in ex.map(one, ids): print(*r, flush=True)
    print('gastado %.3f $' % (b0 - am.balance()))
