import multiprocessing
import time

def worker_unit(task_id, load):
    start = time.time()
    print(f"[START] Task {task_id} (Beban: {load}s) dikerjakan...")
    time.sleep(load)
    end = time.time()
    return task_id, load, start, end

if __name__ == "__main__":
    workloads = [8, 2, 2, 2, 7, 1, 1] 
    num_workers = 3
    
    print(f"--- Simulasi Dynamic Distribution (NRP: 037) ---")
    print(f"Beban kerja: {workloads} | Jumlah Worker: {num_workers}\n")
    
    start_total = time.time()
    
    with multiprocessing.Pool(processes=num_workers) as pool:
        results = [pool.apply_async(worker_unit, (i, w)) for i, w in enumerate(workloads)]
        final_data = [r.get() for r in results]

    end_total = time.time()

    print("\nDetail Eksekusi:")
    print(f"{'Task':<8} | {'Load':<6} | {'Mulai':<8} | {'Selesai':<8}")
    for tid, load, s, e in final_data:
        print(f"{tid:<8} | {load:<6} | {s - start_total:>7.2f}s | {e - start_total:>7.2f}s")

    print(f"\nTotal Waktu Eksekusi: {end_total - start_total:.2f} detik")
    print("Kesimpulan: Worker tidak menunggu satu sama lain (Dynamic).")