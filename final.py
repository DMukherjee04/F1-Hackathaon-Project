import pandas as pd

df_op = pd.read_csv('output.csv')

df_2025 = pd.read_csv('2025_dataset.csv')

df_r1 = df_2025.iloc[0 : 20]
df_r2 = df_2025.iloc[20 : 40]
df_r3 = df_2025.iloc[40 : 60]
df_r4 = df_2025.iloc[60 : 80]
df_r5 = df_2025.iloc[80 : 100]
df_r6 = df_2025.iloc[100 : 120]
df_r7 = df_2025.iloc[120 : 140]
df_r8 = df_2025.iloc[140 : 160]
df_r9 = df_2025.iloc[160 : 179]
df_r10 = df_2025.iloc[179 : 199]
df_r11 = df_2025.iloc[199 : 219]
df_r12 = df_2025.iloc[219 : 239]
df_r13 = df_2025.iloc[239 : 259]
df_r14 = df_2025.iloc[259 : 279]
df_r15 = df_2025.iloc[279 : 299]
df_r16 = df_2025.iloc[299 : 319]
df_r17 = df_2025.iloc[319 : 339]
df_r18 = df_2025.iloc[339 : 359]
df_r19 = df_2025.iloc[359 : 379]
df_r20 = df_2025.iloc[379 : 399]

df_op1 = df_op.iloc[0 : 20]
df_op2 = df_op.iloc[20 : 40]
df_op3 = df_op.iloc[40 : 60]
df_op4 = df_op.iloc[60 : 80]
df_op5 = df_op.iloc[80 : 100]
df_op6 = df_op.iloc[100 : 120]
df_op7 = df_op.iloc[120 : 140]
df_op8 = df_op.iloc[140 : 160]
df_op9 = df_op.iloc[160 : 179]
df_op10 = df_op.iloc[179 : 199]
df_op11 = df_op.iloc[199 : 219]
df_op12 = df_op.iloc[219 : 239]
df_op13 = df_op.iloc[239 : 259]
df_op14 = df_op.iloc[259 : 279]
df_op15 = df_op.iloc[279 : 299]
df_op16 = df_op.iloc[299 : 319]
df_op17 = df_op.iloc[319 : 339]
df_op18 = df_op.iloc[339 : 359]
df_op19 = df_op.iloc[359 : 379]
df_op20 = df_op.iloc[379 : 399]

df_r1 = df_r1.sort_values(by = 'GridPosition')
df_r2 = df_r2.sort_values(by = 'GridPosition')
df_r3 = df_r3.sort_values(by = 'GridPosition')
df_r4 = df_r4.sort_values(by = 'GridPosition')
df_r5 = df_r5.sort_values(by = 'GridPosition')
df_r6 = df_r6.sort_values(by = 'GridPosition')
df_r7 = df_r7.sort_values(by = 'GridPosition')
df_r8 = df_r8.sort_values(by = 'GridPosition')
df_r9 = df_r9.sort_values(by = 'GridPosition')
df_r10 = df_r10.sort_values(by = 'GridPosition')
df_r11 = df_r11.sort_values(by = 'GridPosition')
df_r12 = df_r12.sort_values(by = 'GridPosition')
df_r13 = df_r13.sort_values(by = 'GridPosition')
df_r14 = df_r14.sort_values(by = 'GridPosition')
df_r15 = df_r15.sort_values(by = 'GridPosition')
df_r16 = df_r16.sort_values(by = 'GridPosition')
df_r17 = df_r17.sort_values(by = 'GridPosition')
df_r18 = df_r18.sort_values(by = 'GridPosition')
df_r19 = df_r19.sort_values(by = 'GridPosition')
df_r20 = df_r20.sort_values(by = 'GridPosition')

df_op1_ordered = df_op1.set_index("id").reindex(df_r1["id"]).reset_index()
df_op2_ordered = df_op2.set_index("id").reindex(df_r2["id"]).reset_index()
df_op3_ordered = df_op3.set_index("id").reindex(df_r3["id"]).reset_index()
df_op4_ordered = df_op4.set_index("id").reindex(df_r4["id"]).reset_index()
df_op5_ordered = df_op5.set_index("id").reindex(df_r5["id"]).reset_index()
df_op6_ordered = df_op6.set_index("id").reindex(df_r6["id"]).reset_index()
df_op7_ordered = df_op7.set_index("id").reindex(df_r7["id"]).reset_index()
df_op8_ordered = df_op8.set_index("id").reindex(df_r8["id"]).reset_index()
df_op9_ordered = df_op9.set_index("id").reindex(df_r9["id"]).reset_index()
df_op10_ordered = df_op10.set_index("id").reindex(df_r10["id"]).reset_index()
df_op11_ordered = df_op11.set_index("id").reindex(df_r11["id"]).reset_index()
df_op12_ordered = df_op12.set_index("id").reindex(df_r12["id"]).reset_index()
df_op13_ordered = df_op13.set_index("id").reindex(df_r13["id"]).reset_index()
df_op14_ordered = df_op14.set_index("id").reindex(df_r14["id"]).reset_index()
df_op15_ordered = df_op15.set_index("id").reindex(df_r15["id"]).reset_index()
df_op16_ordered = df_op16.set_index("id").reindex(df_r16["id"]).reset_index()
df_op17_ordered = df_op17.set_index("id").reindex(df_r17["id"]).reset_index()
df_op18_ordered = df_op18.set_index("id").reindex(df_r18["id"]).reset_index()
df_op19_ordered = df_op19.set_index("id").reindex(df_r19["id"]).reset_index()
df_op20_ordered = df_op20.set_index("id").reindex(df_r20["id"]).reset_index()

df_op20_ordered.to_csv('race20.csv', index = False)