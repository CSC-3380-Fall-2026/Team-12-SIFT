import { Pencil, SquarePen, Trash2, Eraser, ScanText } from 'lucide-react';
export type Tool = 'edit' | 'delete' | 'draw'| 'erase' | 'ocr' | null;

type ToolbarProperties = {
    activeTool: Tool;
    onToolChange: (tool: Tool) => void;
    canExtractText: boolean;
    onExtractText: () => void;
    isExtracting: boolean;
};

//====JSX====
export function WorkspaceToolbar(props: ToolbarProperties) {
    return(
        <section className="editing-toolbar" aria-label="Editing tools">
            {/* all these buttons are mode toggles, meaning */}
            {/* you click on the tool first, then on board */}
            <button
                type="button"
                className={props.activeTool === 'edit' ? 'active' : ''}
                onClick={() => props.onToolChange(props.activeTool === 'edit' ? null : 'edit')}
                aria-label="Edit pin"
                title="Edit pin"
            >
                <SquarePen size={24} />
            </button>

            <button
                type="button"
                className={props.activeTool === 'delete' ? 'active' : ''}
                onClick={() => props.onToolChange(props.activeTool === 'delete' ? null : 'delete')}
                aria-label="delete pin"
                title="delete pin"
            >
                <Trash2 size={24} />
            </button>

            <button
                type="button"
                className={props.activeTool === 'draw' ? 'active' : ''}
                onClick={() => props.onToolChange(props.activeTool === 'draw' ? null : 'draw')}
                aria-label="Mark-ups"
                title="Mark-ups"
            >
                <Pencil size={24} />
            </button>

            <button
                type="button"
                className={props.activeTool === 'erase' ? 'active' : ''}
                onClick={() => props.onToolChange(props.activeTool === 'erase' ? null : 'erase')}
                aria-label="Erase mark-ups"
                title="Erase mark-ups"
            >
                <Eraser size={24} />
            </button>

            <button
                type="button"
                className={props.activeTool === 'ocr' ? 'active' : ''}
                onClick={() => props.onToolChange(props.activeTool === 'ocr' ? null : 'ocr')}
                aria-label="Extract text"
                title="Extract text"
                disabled={props.isExtracting}
            >
                <ScanText size={24} />
            </button>

        </section>
    );
}