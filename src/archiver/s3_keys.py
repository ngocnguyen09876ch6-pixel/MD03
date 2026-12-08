from datetime import datetime, timezone
from typing import Optional


def build_s3_key(
    topic: str,
    partition: int,
    offset: int,
    event_time: Optional[str] = None,
) -> str:
    """Builds deterministic S3 object key according to data contract:

    raw/topic=<topic>/dt=<UTC-event-date>/partition=<partition>/offset=<zero-padded-offset>.json
    If event_time is missing or invalid, stores under unknown/ prefix.
    """
    # TODO: Học viên hoàn thiện logic tạo key S3 xác định theo quy ước:
    # 1. offset zero-padded 20 chữ số (f"{offset:020d}")
    # 2. Parse event_time sang UTC date (YYYY-MM-DD)
    # 3. Trả về đúng đường dẫn phân cấp raw/topic=.../dt=.../partition=.../offset=...
    formatted_offset = (f"{offset:020d}")
    
    if not event_time:
         key_prefix =(f"raw/unknown/topic={topic}/" )
    else:
        try:
            if event_time.endswith("Z"):
                event_time = event_time.replace("Z","+00:00")
            # 1. Parse chuỗi thành datetime
            dt = datetime.fromisoformat(event_time)

            # 2. Kiểm tra timezone
            if dt.tzinfo is None or dt.utcoffset() is None:
                raise ValueError("Missing timezone")   
            # 3. Chuyển sang UTC
            dt_utc = dt.astimezone(timezone.utc)

            # 4. Lấy ngày YYYY-MM-DD
            event_date = dt_utc.strftime("%Y-%m-%d")
            key_prefix =(f"raw/topic={topic}/dt={event_date}/")
        except ValueError:
          key_prefix =(f"raw/invalid/topic={topic}/" )
    return (
    f"{key_prefix}"
    f"partition={partition}/offset={formatted_offset}.json"
)
      
        

    
