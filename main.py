import time
import os
from honeygain_bot import HoneygainAutomation

def main():
    custom_coordinates = {
        "honeytab": (89, 57),
        "createaccBtn": (573, 152),
        "createaccEmailBox": (298, 448),
        "createaccfinalBtn": (311, 612),
        "terminalwindow": (1149, 521),
        "closepopupSave": (471, 142),
        "closecheckinboxPopUp": (100, 200),
        "error_pixel_x": 166,       
        "error_pixel_y_start": 410, 
        "error_pixel_y_end": 510,   
        "applyCouponBtn": (228, 331),
        "profile_menu": (584, 153),       
        "logout_btn": (57, 733),        
        "goto_register_btn": (574, 155)  
    }

    total_loops = 3
    time.sleep(3.0)  # Short initial grace period to adjust window focus

    try:
        for i in range(total_loops):
            bot = HoneygainAutomation(
                coordinates=custom_coordinates,
                password="PoweredbySwap321#",
                device_name="Node-{}".format(i),
                coupon_code="SISWA7C9C4"
            )
            
            # Executes the automation sequence which prints progress statistics
            bot.start()
            time.sleep(5.0)  # Cool down buffer between account cycles

        # Send a native desktop notification to inform you that the 3 runs are done
        print("3 cycles finished")

    except KeyboardInterrupt:
        pass

if __name__ == "__main__":
    main()
