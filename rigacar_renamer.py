bl_info = {
    "name": "Rigacar auto renamer",
    "author": "Lancine Doumbia",
    "version": (1, 0, 0),
    "blender": (2, 8, 0),
    "location": "View3D > Sidebar",
    "description": "Renames mesh objects for you when setting up a rigacar rig",
    "warning": "",
    "doc_url": "",
    "category": "Object",
}

import bpy

class RigacarRigName(bpy.types.PropertyGroup):
    car_name: bpy.props.StringProperty(name="Subject name", default="")
        

######################################################################
class WheelFrontRight(bpy.types.Operator):
    bl_idname = "wheel_operator.front_right"
    bl_label = "Make Front Wheel Right Side"
    bl_description = "Description that shows in blender tooltips"
    bl_options = {"REGISTER","UNDO"}


    def execute(self, context):
        subject = context.scene.instance.car_name
        
        obj = context.active_object
        obj.name = f"{subject} - wheel.Ft.R"
        
        self.report({'INFO'}, "Status info")
        return {"FINISHED"}


class WheelFrontLeft(bpy.types.Operator):
    bl_idname = "wheel_operator.front_left"
    bl_label = "Make Front Wheel Left Side"
    bl_description = "Description that shows in blender tooltips"
    bl_options = {"REGISTER","UNDO"}


    def execute(self, context):
        subject = context.scene.instance.car_name

        obj = context.active_object
        obj.name = f"{subject} - wheel.Ft.L"
        
        self.report({'INFO'}, "Status info")
        return {"FINISHED"}
    
    
class WheelExtraFrontRight(bpy.types.Operator):
    bl_idname = "wheel_operator.extra_front_right"
    bl_label = "Make Extra Front Wheel Right Side"
    bl_description = "Description that shows in blender tooltips"
    bl_options = {"REGISTER","UNDO"}


    def execute(self, context):
        subject = context.scene.instance.car_name

        obj = context.active_object
        obj.name = f"{subject} - wheel.Ft.R.001"
        
        self.report({'INFO'}, "Status info")
        return {"FINISHED"}
    
    
class WheelExtraFrontLeft(bpy.types.Operator):
    bl_idname = "wheel_operator.extra_front_left"
    bl_label = "Make Extra Front Wheel Left Side"
    bl_description = "Description that shows in blender tooltips"
    bl_options = {"REGISTER","UNDO"}


    def execute(self, context):
        subject = context.scene.instance.car_name

        obj = context.active_object
        obj.name = f"{subject} - wheel.Ft.L.001"
        
        self.report({'INFO'}, "Status info")
        return {"FINISHED"}


#######################################################
class WheelRearRight(bpy.types.Operator):
    bl_idname = "wheel_operator.rear_right"
    bl_label = "Make Rear Wheel Right Side"
    bl_description = "Description that shows in blender tooltips"
    bl_options = {"REGISTER","UNDO"}


    def execute(self, context):
        subject = context.scene.instance.car_name

        obj = context.active_object
        obj.name = f"{subject} - wheel.Bk.R"
        
        self.report({'INFO'}, "Status info")
        return {"FINISHED"}


class WheelRearLeft(bpy.types.Operator):
    bl_idname = "wheel_operator.rear_left"
    bl_label = "Make Rear Wheel Left Side"
    bl_description = "Description that shows in blender tooltips"
    bl_options = {"REGISTER","UNDO"}


    def execute(self, context):
        subject = context.scene.instance.car_name

        obj = context.active_object
        obj.name = f"{subject} - wheel.Bk.L"
        
        self.report({'INFO'}, "Status info")
        return {"FINISHED"}
    
    
class WheelExtraRearRight(bpy.types.Operator):
    bl_idname = "wheel_operator.extra_rear_right"
    bl_label = "Make Extra Rear Wheel Right Side"
    bl_description = "Description that shows in blender tooltips"
    bl_options = {"REGISTER","UNDO"}


    def execute(self, context):
        subject = context.scene.instance.car_name

        obj = context.active_object
        obj.name = f"{subject} - wheel.Bk.R.001"
        
        self.report({'INFO'}, "Status info")
        return {"FINISHED"}
    
    
class WheelExtraRearLeft(bpy.types.Operator):
    bl_idname = "wheel_operator.extra_rear_left"
    bl_label = "Make Extra Rear Wheel Left Side"
    bl_description = "Description that shows in blender tooltips"
    bl_options = {"REGISTER","UNDO"}


    def execute(self, context):
        subject = context.scene.instance.car_name

        obj = context.active_object
        obj.name = f"{subject} - wheel.Bk.L.001"
        
        self.report({'INFO'}, "Status info")
        return {"FINISHED"}

class WheelExtraRearRightTwo(bpy.types.Operator):
    bl_idname = "wheel_operator.extra_rear_right_two"
    bl_label = "Make Second Extra Rear Wheel Right Side"
    bl_description = "Description that shows in blender tooltips"
    bl_options = {"REGISTER","UNDO"}


    def execute(self, context):
        subject = context.scene.instance.car_name

        obj = context.active_object
        obj.name = f"{subject} - wheel.Bk.R.002"
        
        self.report({'INFO'}, "Status info")
        return {"FINISHED"}
    
    
class WheelExtraRearLeftTwo(bpy.types.Operator):
    bl_idname = "wheel_operator.extra_rear_left_two"
    bl_label = "Make Second Extra Rear Wheel Left Side"
    bl_description = "Description that shows in blender tooltips"
    bl_options = {"REGISTER","UNDO"}


    def execute(self, context):
        subject = context.scene.instance.car_name

        obj = context.active_object
        obj.name = f"{subject} - wheel.Bk.L.002"
        
        self.report({'INFO'}, "Status info")
        return {"FINISHED"}

class RigacarBody(bpy.types.Operator):
    bl_idname = "body_operator.body"
    bl_label = "Make Body"
    bl_description = "Description that shows in blender tooltips"
    bl_options = {"REGISTER","UNDO"}


    def execute(self, context):
        subject = context.scene.instance.car_name

        obj = context.active_object
        obj.name = f"{subject} - body"
        
        self.report({'INFO'}, "Status info")
        return {"FINISHED"}

################################################
class RigacarPanel(bpy.types.Panel):
    bl_idname = "this_panel.rename_objects_easy"
    bl_label = "Rigacar Part Rename"
    bl_space_type = "VIEW_3D"
    bl_region_type = "UI"
    bl_category = "Rigacar"

    @classmethod
    def poll(cls,context):
        return context.object.mode == "OBJECT"

    def draw(self, context):
        layout = self.layout
        naming = context.scene.instance

         ### design your panel here ###
        layout.prop(naming, "car_name")
        
        layout.operator(RigacarBody.bl_idname, text="Body")

        rowC = layout.row()
        rowC.operator(WheelExtraRearRightTwo.bl_idname,text="BR2")
        rowC.operator(WheelExtraRearLeftTwo.bl_idname,text="BL2")
        
        rowB = layout.row()
        rowB.operator(WheelExtraRearRight.bl_idname,text="BR1")
        rowB.operator(WheelExtraRearLeft.bl_idname,text="BL1")
        
        
        box = layout.box().row()
        box.operator(WheelRearRight.bl_idname,text="BR")
        box.operator(WheelRearLeft.bl_idname,text="BL")
        
        
        box2 = layout.box().row()
        box2.operator(WheelFrontRight.bl_idname,text="FR")
        box2.operator(WheelFrontLeft.bl_idname,text="FL")
        
        row2 = layout.row()
        row2.operator(WheelExtraFrontRight.bl_idname,text="FR1")
        row2.operator(WheelExtraFrontLeft.bl_idname,text="FL1")


classes = [

RigacarRigName,

RigacarBody,

WheelFrontRight,
WheelFrontLeft,

WheelExtraFrontRight,
WheelExtraFrontLeft,


WheelRearRight,
WheelRearLeft,

WheelExtraRearRight,
WheelExtraRearLeft,

WheelExtraRearRightTwo,
WheelExtraRearLeftTwo,


RigacarPanel,

]
    
def register():
    for cls in classes:
        bpy.utils.register_class(cls)
    bpy.types.Scene.instance = bpy.props.PointerProperty(type=RigacarRigName)
    
def unregister():
    for cls in reversed(classes):
        bpy.utils.unregister_class(cls)
    del bpy.types.Scene.instance
    
if __name__ == "__main__":
    register()