import {
    Upload, Type, Pencil, Hand, MousePointer2
} from 'lucide-react';

type Tool = 'select' | 'move' | 'draw';

type WorkspaceNavbarProps = {
    onUploadClick?: () => void;
    onAddTextClick?: () => void;
    activeTool?: Tool;
    onSelectTool?: (tool: Tool) => void;
};

export function WorkspaceNavbar({
    onUploadClick,
    onAddTextClick,
    activeTool,
    onSelectTool,
}: WorkspaceNavbarProps) {
    return (
        <section className="editing-toolbar" aria-label="Editing tools">
            <button type="button" aria-label="Upload media" title="Upload media" onClick={onUploadClick}>
                <Upload size={24} />
            </button>
            <button type="button" aria-label="Edit text" title="Edit text" onClick={onAddTextClick}>
                <Type size={24} />
            </button>
            <button type="button" aria-label="Draw" title="Draw" onClick={() => onSelectTool?.('draw')} className={activeTool === 'draw' ? 'active-tool' : ''}>
                <Pencil size={24} />
            </button>
            <button type="button" aria-label="Move" title="Move" onClick={() => onSelectTool?.('move')} className={activeTool === 'move' ? 'active-tool' : ''}>
                <Hand size={24} />
            </button>
            <button type="button" aria-label="Select" title="Select" onClick={() => onSelectTool?.('select')} className={activeTool === 'select' ? 'active-tool' : ''}>
                <MousePointer2 size={24} />
            </button>
        </section>
    );
}